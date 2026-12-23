from types import SimpleNamespace
from unittest import IsolatedAsyncioTestCase, TestCase
from unittest.mock import AsyncMock, patch

from .. import client as client_module
from .. import ram
from ..client import InazumaEleven3Client, Snapshot
from ..death import (CONTROL_PASSES, END_OF_MATCH, LOST_SCORE, TITLE_PASSES, DeathTracker, MatchState, lose_writes,
                     match_state, points_left, title_writes)

FIELD = MatchState(False, 0, 0, bytes(2), 0, 61800, 0, False)
"""Free control on a map at the story step of the match against The Empire."""


def state(**changes) -> MatchState:
    return FIELD._replace(**changes)


def match(**changes) -> MatchState:
    return state(**{"playing": True, "phase": 1} | changes)


LOST = match(result=3, phase=5, goals=bytes([0, 2]))


def run(tracker: DeathTracker, *states: MatchState, penalty: bool = True) -> list[tuple[bool, str | None]]:
    return [tracker.in_game(each, penalty) for each in states]


def sent(tracker: DeathTracker, *states: MatchState) -> list[bool]:
    return [send for send, _ in run(tracker, *states)]


class TestSendDeath(TestCase):
    def test_defeat_that_ends_the_game(self) -> None:
        """The Empire or Unicorn lost: the title screen (C92)."""
        tracker = DeathTracker()
        self.assertFalse(any(sent(tracker, state(), match(), LOST, LOST)))
        self.assertEqual([False] * (TITLE_PASSES - 1) + [True, False],
                         [tracker.on_title_screen() for _ in range(TITLE_PASSES + 1)])

    def test_game_over_without_a_result(self) -> None:
        """Unicorn lost 0-5, seen in the game: no result, the title screen comes straight from the match (C93)."""
        over = match(phase=5, goals=bytes([0, 5]), scene_running=True)
        for expected, states in ((1, (match(phase=4), over)), (0, (match(phase=4), match(phase=4, goals=over.goals))),
                                 (0, (match(goals=LOST_SCORE), over._replace(goals=LOST_SCORE)))):
            tracker = DeathTracker()
            self.assertFalse(any(sent(tracker, *states)))
            self.assertEqual(expected, sum(tracker.on_title_screen() for _ in range(TITLE_PASSES * 3)))

    def test_map_code_empty_for_a_moment(self) -> None:
        tracker = DeathTracker()
        sent(tracker, match(), LOST)
        self.assertFalse(tracker.on_title_screen())
        self.assertFalse(any(sent(tracker, state(result=3, story_step=61900))))
        self.assertFalse(any(tracker.on_title_screen() for _ in range(TITLE_PASSES)))

    def test_defeat_then_control_at_the_same_step(self) -> None:
        tracker = DeathTracker()
        after = state(result=3, phase=5, goals=LOST.goals)
        self.assertEqual([False] * (CONTROL_PASSES + 3) + [True, False],
                         sent(tracker, match(), LOST, after._replace(scene_running=True), after,
                              after._replace(scene_running=True), *[after] * (CONTROL_PASSES + 1))[1:])

    def test_story_goes_on(self) -> None:
        tracker = DeathTracker()
        self.assertFalse(any(sent(tracker, match(), LOST, state(result=3, scene_running=True), state(result=3),
                                  *[state(result=3, story_step=61900)] * CONTROL_PASSES)))

    def test_match_played_again(self) -> None:
        """The phase of the lost match stays for a moment in the new one."""
        self.assertEqual([False, False, False, True, False],
                         sent(DeathTracker(), match(), LOST, match(phase=5), match(phase=0), match()))

    def test_second_part_of_the_match(self) -> None:
        first_part_lost = match(result=3, phase=2, goals=bytes([0, 1]))
        self.assertFalse(any(sent(DeathTracker(), match(), first_part_lost, state(result=3, scene_running=True),
                                  match(phase=2), match(phase=3), match(phase=4), match(phase=5))))

    def test_challenge_lost_counts_once(self) -> None:
        after = state(result=3, challenge_losses=1)
        self.assertEqual(1, sum(sent(DeathTracker(), match(), match(challenge_losses=1),
                                     match(result=3, challenge_losses=1), *[after] * (CONTROL_PASSES * 3))))

    def test_running_away_from_a_random_challenge(self) -> None:
        """Seen in the game: "not won" for a moment on the way back to the map, the counter of losses unchanged (C94)."""
        before = state(challenge=True)
        self.assertFalse(any(sent(DeathTracker(), state(), before, before._replace(result=3),
                                  *[state()] * (CONTROL_PASSES * 2))))

    def test_random_challenge_lost(self) -> None:
        before, goals = state(challenge=True), bytes([0, 1])
        after = state(challenge_losses=1, goals=goals, phase=2)
        self.assertEqual(1, sum(sent(DeathTracker(), before, match(challenge=True),
                                     before._replace(result=3, phase=2, goals=goals), *[after] * (CONTROL_PASSES * 2))))

    def test_nothing_to_send(self) -> None:
        for name, states in {
            "won": (match(), match(result=1, phase=5), *[state(result=1)] * CONTROL_PASSES),
            "fled": (match(), *[state()] * CONTROL_PASSES),
            "client started after a defeat": [state(result=3, challenge_losses=4)] * CONTROL_PASSES,
        }.items():
            with self.subTest(name):
                self.assertFalse(any(sent(DeathTracker(), *states)))

    def test_loaded_save_is_not_a_defeat(self) -> None:
        tracker = DeathTracker()
        sent(tracker, state())
        tracker.on_title_screen()
        self.assertFalse(any(sent(tracker, *[state(challenge_losses=1, result=3)] * CONTROL_PASSES)))


class TestReceiveDeath(TestCase):
    def test_in_a_match_it_is_lost_and_sends_nothing(self) -> None:
        tracker = DeathTracker()
        tracker.in_game(match())
        tracker.receive()
        forced = match(goals=LOST_SCORE)
        self.assertEqual([(False, "lose"), (False, "lose"), (False, None)],
                         run(tracker, match(), forced, forced._replace(result=3)))
        self.assertFalse(any(tracker.on_title_screen() for _ in range(TITLE_PASSES)))

    def test_random_challenge_waits_for_the_kick_off(self) -> None:
        tracker, before = DeathTracker(), state(challenge=True)
        tracker.receive()
        played = match(challenge=True)
        over = before._replace(result=3, phase=2, goals=LOST_SCORE)
        after = state(challenge_losses=1, goals=LOST_SCORE, phase=2)
        self.assertEqual([(False, None)] * 2 + [(False, "lose")] * 2 + [(False, None)] * (CONTROL_PASSES + 3),
                         run(tracker, before, before, played, played, over, *[after] * (CONTROL_PASSES + 2)))

    def test_random_challenge_fled_with_a_death_waiting(self) -> None:
        tracker, before = DeathTracker(), state(challenge=True)
        tracker.receive()
        self.assertEqual([None, None, "points", None], [action for _, action in run(
            tracker, before, before._replace(result=3), state(), state())])

    def test_client_restarted_during_a_forced_loss(self) -> None:
        tracker = DeathTracker()
        forced = match(goals=LOST_SCORE)
        self.assertEqual((False, "lose"), tracker.in_game(forced))
        self.assertFalse(any(sent(tracker, forced._replace(result=3), *[state(result=3)] * CONTROL_PASSES)))

    def test_second_part_of_a_forced_loss(self) -> None:
        """The final, seen in the game: first half lost 0-40, a scene on the map, second half, title screen (C99)."""
        first, second = match(goals=LOST_SCORE), match(phase=4, goals=LOST_SCORE)
        for others in (LOST_SCORE, bytes([0, 41])):  # the opponents may score again before the match ends
            tracker = DeathTracker()
            run(tracker, state(), match())
            tracker.receive()
            self.assertEqual([(False, "lose"), (False, "lose")], run(tracker, match(), first))
            between = (first._replace(phase=2), state(phase=2, goals=LOST_SCORE, scene_running=True),
                       match(phase=3, goals=bytes(2)))
            self.assertFalse(any(sent(tracker, *between)))
            self.assertEqual([(False, "lose")] * 2, run(tracker, second, second._replace(goals=others)))
            run(tracker, match(phase=5, goals=others))
            self.assertFalse(any(tracker.on_title_screen() for _ in range(TITLE_PASSES * 3)))

    def test_new_match_after_a_forced_loss(self) -> None:
        """The score and the phase of the match lost may stay in memory for a moment: the new match is not lost."""
        tracker = DeathTracker()
        run(tracker, state(), match())
        tracker.receive()
        run(tracker, match(), match(goals=LOST_SCORE), state(phase=5, goals=LOST_SCORE))
        self.assertEqual([None] * 3, [action for _, action in run(
            tracker, match(phase=5, goals=LOST_SCORE), match(phase=0), match())])

    def test_outside_a_match(self) -> None:
        tracker = DeathTracker()
        tracker.receive()
        self.assertEqual([(False, "points"), (False, None)], run(tracker, state(scene_running=True), state()))
        tracker.receive()
        self.assertEqual([(False, None), (False, "title"), (False, None)],
                         run(tracker, state(scene_running=True), state(), state(), penalty=False))

    def test_dropped_on_the_title_screen(self) -> None:
        tracker = DeathTracker()
        tracker.receive()
        tracker.on_title_screen()
        self.assertEqual((False, None), tracker.in_game(state()))


class TestWrites(TestCase):
    def test_points_left(self) -> None:
        self.assertEqual([0, 0, 1, 4, 80, 152], [points_left(n) for n in (0, 1, 2, 5, 100, 190)])

    def test_writes(self) -> None:
        self.assertEqual({ram.MATCH_GOALS: b"\0\x28", ram.MATCH_TIME: END_OF_MATCH.to_bytes(4, "little") * 2},
                         dict(lose_writes(match())))
        self.assertNotIn(ram.MATCH_TIME, dict(lose_writes(match(clock=END_OF_MATCH))))
        self.assertEqual([(0x72DF008, bytes(8)), (0x72DEA04, b"\1\0\0\0"), (0x72DEA30, b"\5\0\0\0")], title_writes())

    def test_match_state(self) -> None:
        def read(mode: int, kind: int) -> MatchState:
            return match_state(bytes([mode, 0, 0, 0]), bytes([kind, 0, 0, 0]), b"\3\0\0\0", b"\4", b"\1\2",
                               (27000).to_bytes(4, "little"), 61800, b"\1\0\0\0", bytes(8))
        self.assertEqual(MatchState(True, 3, 4, b"\1\2", 27000, 61800, 1, False), read(54, 3))
        self.assertEqual((False, True), (read(54, 2).playing, read(54, 2).challenge))
        self.assertFalse(read(131, 1).playing)
        kicked_off = match_state(b"\x36\0\0\0", b"\2\0\0\0", bytes(4), b"\1", bytes(2), bytes(4), 40800, bytes(4), bytes(8))
        self.assertEqual((True, True), (kicked_off.playing, kicked_off.challenge))


class TestClientDeathLink(IsolatedAsyncioTestCase):
    async def asyncSetUp(self) -> None:
        self.client = InazumaEleven3Client()
        self.memory: dict[int, bytes] = {ram.GAME_MODE: b"\x83\0\0\0", ram.MATCH_KIND: b"\1\0\0\0"}
        self.ctx = SimpleNamespace(slot_data={"death_link": 1, "death_link_penalty": 0}, tags={"DeathLink"}, slot=1,
                                   player_names={1: "Mark"}, last_death_link=0.0, bizhawk_ctx=None,
                                   send_death=AsyncMock(), update_death_link=AsyncMock())
        self.snapshot = Snapshot(b"mr88b41\0", 61800, bytes(128), bytes(1024),
                                 {"Prestige Points": 100, "Friendship Points": 11}, 0)

        async def read(_, wanted):
            return [self.memory.get(address, bytes(size)) for address, size, _domain in wanted]
        self.write = AsyncMock(return_value=True)
        for name, replacement in {"read": read, "guarded_write": self.write, "display_message": AsyncMock()}.items():
            patcher = patch.object(client_module.bizhawk, name, replacement)
            patcher.start()
            self.addCleanup(patcher.stop)

    async def step(self) -> Snapshot:
        return await self.client.handle_death_link(self.ctx, self.snapshot)

    async def test_received_outside_a_match(self) -> None:
        self.assertEqual(self.snapshot, await self.step())
        self.ctx.last_death_link = 5.0
        self.assertEqual({"Prestige Points": 80, "Friendship Points": 8}, (await self.step()).points)
        self.assertEqual(1, self.write.await_count)
        await self.step()
        self.assertEqual(1, self.write.await_count)

    async def test_title_screen_tried_again_when_the_game_moved_on(self) -> None:
        self.ctx.slot_data["death_link_penalty"] = 1
        self.ctx.last_death_link = 5.0
        self.write.return_value = False
        await self.step()
        self.write.return_value = True
        await self.step()
        await self.step()
        self.assertEqual(2, self.write.await_count)

    async def test_match_lost(self) -> None:
        self.memory |= {ram.GAME_MODE: b"\x36\0\0\0", ram.MATCH_KIND: b"\3\0\0\0", ram.MATCH_PHASE: b"\1"}
        await self.step()
        self.memory[ram.MATCH_RESULT] = b"\3\0\0\0"
        await self.step()
        self.memory[ram.GAME_MODE] = b"\x83\0\0\0"
        for _ in range(CONTROL_PASSES + 2):
            await self.step()
        self.ctx.send_death.assert_awaited_once_with("Mark lost a match.")

    async def test_off(self) -> None:
        self.ctx.slot_data = {}
        self.ctx.last_death_link = 5.0
        await self.step()
        self.write.assert_not_awaited()
