"""DeathLink (options death_link and death_link_penalty, research/decisions.md, C92 and D45), with the rules of the
worlds of the first two games.

A death is a defeat: a match lost, when the game itself writes "not won" as its result (ram.MATCH_RESULT), or a challenge
(mini-match) lost, when its counter of challenges lost goes up. Running away from a random challenge is counted apart and
sends nothing: the game writes "not won" for a moment there too, so its result is not looked at (C94).

After a defeat the game does one of these, and only the first three are sent:
- it goes back to the title screen, straight from the match, without writing a result;
- it gives control back at the story step of the match, on CONTROL_PASSES passes in a row (between two parts of a
  scene, it gives it back for a moment);
- it starts the match again at that step (the phase of the new match tells it from the next case);
- it starts the second part of the same match (a scene splits the longest ones at half time), or the story goes on: the
  defeat was part of the story.

A received death:
- during a match or a challenge makes it lost: the score goes to 0-40 and the clock past the end, written again at each
  pass until it ends (a random challenge: once it is kicked off, as its other screens look like scenes);
- elsewhere, depends on death_link_penalty: 20% of the Prestige and Friendship Points, rounded up (points_left), or back
  to the title screen, once no scene runs;
- on the title screen, is dropped.
A defeat caused by a received death sends nothing back, even if the client is restarted before the match ends, or if a
scene splits the match in two parts: the second part is lost at once too.
"""
from __future__ import annotations

from typing import NamedTuple

from . import ram

END_OF_MATCH = 200_000
"""Clock written to end the match being played: past the end of both halves of any match (30 per second)."""
LOST_SCORE = bytes([0, 40])
"""Score (us, them) of a match lost because of a received death: too far to come back during the added time."""
CONTROL_PASSES = 10
"""Passes in a row (one every 0.5 s or so) with the player in control before a defeat is sent that way."""
TITLE_PASSES = 4
"""Passes in a row on the title screen before a defeat is sent that way."""


def points_left(total: int) -> int:
    """What remains of `total` points after a death: 20% are lost, rounded up."""
    return total - (total + 4) // 5


class MatchState(NamedTuple):
    playing: bool
    """The game shows a match or a story challenge, its line-up and kick-off screens included, or a random challenge that
    is being played."""
    result: int
    """ram.MATCH_RESULT: 0 not known yet, 1 won, 3 not won."""
    phase: int
    """ram.MATCH_PHASE."""
    goals: bytes
    """Our goals, then theirs."""
    clock: int
    story_step: int
    challenge_losses: int
    scene_running: bool
    challenge: bool = False
    """A random challenge, from its first screen to the return to the map, or a scene shown by the match engine."""


def match_state(mode: bytes, kind: bytes, result: bytes, phase: bytes, goals: bytes, clock: bytes, story_step: int,
                losses: bytes, scene: bytes) -> MatchState:
    number = [int.from_bytes(data, "little") for data in (mode, kind, result, clock, losses)]
    challenge = number[1] == ram.KIND_CHALLENGE
    playing = number[0] == ram.MODE_MATCH and (not challenge or phase[0] == ram.PHASE_FIRST_HALF)
    return MatchState(playing, number[2], phase[0], goals, number[3], story_step, number[4], any(scene), challenge)


class DeathTracker:
    """What to do with the match state read at each pass of the client: send a death, make a match lost, take points,
    go back to the title screen."""

    def __init__(self) -> None:
        self.received = False
        """A death was received and not applied yet."""
        self.clear()

    def clear(self) -> None:
        self.last: MatchState | None = None
        self.forced = False
        """The match being played is lost because of a received death: its defeat sends nothing."""
        self.counted = False
        """The defeat of the current match is handled (a story challenge lost may show it twice: counter and result)."""
        self.lost_at: int | None = None
        """Story step of a defeat waiting to be sent."""
        self.control = 0
        """Passes in a row with the player in control, or on the title screen, while a defeat is waiting."""
        self.new_match = False
        """A match started after the defeat waiting to be sent: its phase will tell which part it is."""

    def receive(self) -> None:
        self.received = True

    def on_title_screen(self) -> bool:
        """Whether a death is to be sent: the match just lost ended the game. Nothing else stays pending: the counters
        of the save loaded next are not new defeats."""
        self.received = False
        last = self.last
        if (last is not None and self.lost_at is None and last.playing and last.result == 0
                and not self.forced and not self.counted and last.phase in (ram.PHASE_BREAK, ram.PHASE_OVER)
                and last.goals[0] <= last.goals[1]):
            self.lost_at = last.story_step  # a defeat that ends the game: no result is written (C93)
        if self.lost_at is None:
            self.clear()
            return False
        if self.last is not None:  # first pass here
            self.last, self.control = None, 0
        self.control += 1
        if self.control < TITLE_PASSES:
            return False
        self.clear()
        return True

    def in_game(self, state: MatchState, points_penalty: bool = True) -> tuple[bool, str | None]:
        """(send a death now, action for a received death: "lose" this match, take "points", go to the "title" screen, or
        None)."""
        last, send = self.last, False
        started = state.playing and (last is None or not last.playing or (last.result != 0 and state.result == 0))
        if started:
            # Forced before the client was restarted, or a new match.
            self.forced = last is None and state.goals[1] >= LOST_SCORE[1]
            self.counted = False
            self.new_match = self.lost_at is not None
        if (state.playing and state.phase in (ram.PHASE_BEFORE_SECOND_HALF, ram.PHASE_SECOND_HALF)
                and state.goals[1] >= LOST_SCORE[1]):
            # A scene split the match after a first half already lost that way: the map was shown for a moment, and the
            # game gives the score back only once the second half starts. A new match never shows these phases first.
            self.forced = True
        if self.new_match and state.playing and state.result == 0:
            # The phase of the match just lost may still be there: wait for one that belongs to the new match.
            if state.phase in (0, ram.PHASE_FIRST_HALF):
                send = self.lost_at == state.story_step  # the match is played again
                self.lost_at, self.new_match = None, False
            elif state.phase in (ram.PHASE_BEFORE_SECOND_HALF, ram.PHASE_SECOND_HALF):
                self.lost_at, self.new_match = None, False  # the second part of the same match
        if last is not None and not self.counted and (
                state.challenge_losses == last.challenge_losses + 1
                or (state.result == ram.RESULT_NOT_WON and last.result != ram.RESULT_NOT_WON and not state.challenge)):
            self.counted = True
            # A match in two parts keeps its score: one already lost by LOST_SCORE is not a death of this player either.
            if not self.forced and state.goals[1] < LOST_SCORE[1]:
                self.lost_at, self.control, self.new_match = last.story_step, 0, False
        self.last = state
        if not state.playing:
            self.forced = False
        if self.lost_at is not None and not state.playing:
            if state.story_step != self.lost_at:
                self.lost_at = None  # the story went on
            elif state.scene_running:
                self.control = 0
            else:
                self.control += 1
                if self.control >= CONTROL_PASSES:
                    send, self.lost_at = True, None
        action = None
        over = state.result != 0
        if self.received:
            if state.playing and not over:
                action, self.forced, self.received = "lose", True, False
            elif state.challenge:
                pass  # not kicked off yet, or over: wait for the kick-off or the map
            elif points_penalty:
                action, self.received = "points", False
            elif not state.playing and not state.scene_running:
                action, self.received = "title", False
        elif self.forced and state.playing and not over:
            action = "lose"  # keep the match lost until it ends
        return send, action


def lose_writes(state: MatchState) -> list[tuple[int, bytes]]:
    writes = [(ram.MATCH_GOALS, LOST_SCORE)]
    if state.clock < END_OF_MATCH:
        writes.append((ram.MATCH_TIME, END_OF_MATCH.to_bytes(4, "little") * 2))
    return writes


def title_writes() -> list[tuple[int, bytes]]:
    """Ask the scene manager for the title screen. The game leaves the map code in memory on that way: it is emptied, as on
    any other title screen, so that nothing is read or written there until a save is loaded (C93)."""
    return [(ram.CURRENT_MAP, bytes(8)), (ram.SCREEN_CHANGE, (1).to_bytes(4, "little")),
            (ram.SCENE_STEP, ram.SCENE_CHANGE_STEP.to_bytes(4, "little"))]
