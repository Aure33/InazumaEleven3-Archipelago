from dataclasses import dataclass

from Options import Choice, DeathLink, DefaultOnToggle, PerGameCommonOptions, Range, Toggle


class Goal(Choice):
    """
    What wins the game.
    chapter: the end of the chapter set by Goal Chapter (10 is the whole story: beat Little Gigantes).
    team_ogre: for a longer game, and only with Team Ogre Attacks! (Bomb Blast and Lightning Bolt do not have this
    match). The whole story, then the quest that starts in the Central Park of Liocott Island after it: go to the
    future, look for Canon, and beat Team Ogre in their stadium. Goal Chapter is ignored. The quest has no checks.
    """

    display_name = "Goal"
    option_chapter = 0
    option_team_ogre = 1
    default = 0


class GoalChapter(Range):
    """
    With the goal "chapter": the chapter whose end wins the game. Only the locations up to that chapter are included.
    10 is the whole story: beat Little Gigantes.
    """

    display_name = "Goal Chapter"
    range_start = 1
    range_end = 10
    default = 10


class ProgressiveChapters(DefaultOnToggle):
    """
    A new chapter waits for one more Progressive Chapter item. The chapter starts, then its story stops: you can walk
    and travel as usual, but the next scene does not come until the item is received. Play with the client connected:
    it is the client that holds and releases the story.
    """

    display_name = "Progressive Chapters"


class DeathLinkPenalty(Choice):
    """
    With Death Link, what a death received outside a match does (during a match or a challenge, it is always lost 0-40).
    points: you lose 20% of your Prestige and Friendship Points.
    title_screen: the game goes back to the title screen: you go on from your last save.
    """

    display_name = "Death Link Penalty"
    option_points = 0
    option_title_screen = 1
    default = 0


class ExpMultiplier(Choice):
    """
    Multiplies the experience your players gain: x1 (the game as it is), x1_25, x1_5, x2, x3, x4 or x5. Parts of a
    point are lost (x1_25 on 9 points gives 11). The screen that announces the gain may still show the normal amount.
    Connect the client before playing: otherwise it only applies once the game is restarted.
    """

    display_name = "Experience Multiplier"
    option_x1 = 100
    option_x1_25 = 125
    option_x1_5 = 150
    option_x2 = 200
    option_x3 = 300
    option_x4 = 400
    option_x5 = 500
    default = 100


class ShopChecks(Range):
    """
    The first purchase of a shop good sends a check: this sets how many goods of each shop are checks, cheapest first
    (0 for none, 8 at most). Prices stay the same; once bought, the good is sold as usual. Nothing needed to go on is
    placed in a shop. In the shop, a good still to buy takes the name of what it sends and of the player who gets it.
    """

    display_name = "Shop Checks"
    range_start = 0
    range_end = 8
    default = 0


class CaptainChests(Toggle):
    """
    Adds the 31 chests of six places of Japan that open once you beat a captain of the Exhibition Route: Hokkaido (12),
    Kyoto (7), Ehime (5), Inazuma Station (3), Umbrella Junior High (3) and Royal Academy (1). The captains wait on the
    map from chapter 2 on. Nothing needed to go on is placed there. Off: these chests keep their own items.
    """

    display_name = "Captain Chests"


class FriendlyMatches(Toggle):
    """
    Winning a friendly match of the Extra Competition Route (offered by Mr Firewill in the Raimon dormitory) sends a
    check, against each of these 5 teams: All-Girls, Neo National, Big Waves, Desert Lions and Fire Dragon. A team's
    check belongs to the chapter after the one that puts it on the route.
    """

    display_name = "Friendly Matches"


class FriendlyMatchGrades(Choice):
    """
    With Friendly Matches, the grade of a win sends more checks. A better grade also sends the lower ones, and the game
    keeps your best one.
    off: no grade checks.
    a: one more check per team for grade A (win by 3 goals or more).
    a_and_s: also grade S (win by 5 goals or more without conceding). Nothing needed to go on is placed there.
    """

    display_name = "Friendly Match Grades"
    option_off = 0
    option_a = 1
    option_a_and_s = 2
    default = 0


class FriendlyMatchExtraTeams(Toggle):
    """
    With Friendly Matches, 14 more teams are checks: the 13 of the Exhibition Route, whose captains wait on the map from
    chapter 2 on (Farm, Otaku, Shuriken, Umbrella, Mary Times, Wild, Brainwashing, Alpine, Occult, Cloister Divinity,
    Royal Academy, Fauxshore, Kirkwood), and Team D on the Mystery Competition Route. Some captains are behind a region
    map or another captain. Nothing needed to go on is placed there. Friendly Match Grades counts for them too.
    """

    display_name = "Friendly Match Extra Teams"


class ChallengeWins(Range):
    """
    Winning challenges (the mini-matches met at random while walking around) sends checks at 1, 3, 5, 10, 15, 20, 25,
    30, 40 and 50 wins. This sets how many of these tiers are locations: 0 for none, 10 for all of them (up to 50
    wins). The story's challenges do not count (if one is lost and the story goes on anyway, it costs one challenge
    more). No tier with the goal at chapter 1.
    """

    display_name = "Challenge Wins"
    range_start = 0
    range_end = 10
    default = 0


class Recruits(Range):
    """
    Recruiting players sends checks at 1, 2, 3, 5, 8, 10, 15, 20, 25 and 30 players recruited. Use the Connection System
    (the terminal of the dormitory or of the team bus, from the middle of chapter 3 on): choose a player, pay in
    Friendship Points, then find the player on the map. This sets how many of these tiers are locations: 0 for none, 10
    for all of them (up to 30 players). Only players beyond the story team count. No tier with the goal before chapter 4;
    15 players waits for chapter 7, 20 for chapter 8, and 25 or more for chapter 10.
    """

    display_name = "Recruits"
    range_start = 0
    range_end = 10
    default = 0


class SpecialRecruits(Toggle):
    """
    Three captains are locations of their own: Dolph Hensen (Big Waves; he wants Hurley Kane in your party), Bilal Kalil
    (Desert Lions) and Changsu Choi (Fire Dragon). Recruit them from their team with the recruiting machine of the
    dormitory, find them on the map and beat them. Only with the goal at chapter 6 or later.
    """

    display_name = "Special Recruits"


@dataclass
class InazumaEleven3Options(PerGameCommonOptions):
    goal: Goal
    goal_chapter: GoalChapter
    progressive_chapters: ProgressiveChapters
    exp_multiplier: ExpMultiplier
    shop_checks: ShopChecks
    captain_chests: CaptainChests
    friendly_matches: FriendlyMatches
    friendly_match_grades: FriendlyMatchGrades
    friendly_match_extra_teams: FriendlyMatchExtraTeams
    challenge_wins: ChallengeWins
    recruits: Recruits
    special_recruits: SpecialRecruits
    death_link: DeathLink
    death_link_penalty: DeathLinkPenalty
