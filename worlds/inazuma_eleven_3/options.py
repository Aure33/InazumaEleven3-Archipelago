from dataclasses import dataclass

from Options import Choice, PerGameCommonOptions, Range, Toggle


class GoalChapter(Range):
    """
    The chapter whose end wins the game. Only the locations up to that chapter are included. 10 is the whole story:
    beat Little Gigantes.
    """

    display_name = "Goal Chapter"
    range_start = 1
    range_end = 10
    default = 10


class ProgressiveChapters(Toggle):
    """
    A new chapter waits for one more Progressive Chapter item. The chapter starts, then its story stops: you can walk
    and travel as usual, but the next scene does not come until the item is received. For now only chapters 2 and 3
    wait. Play with the client connected: it is the client that holds and releases the story.
    """

    display_name = "Progressive Chapters"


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
    placed in a shop. The shop does not yet show what a good sends.
    """

    display_name = "Shop Checks"
    range_start = 0
    range_end = 8
    default = 0


@dataclass
class InazumaEleven3Options(PerGameCommonOptions):
    goal_chapter: GoalChapter
    progressive_chapters: ProgressiveChapters
    exp_multiplier: ExpMultiplier
    shop_checks: ShopChecks
