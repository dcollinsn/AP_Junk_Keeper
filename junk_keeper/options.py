from dataclasses import dataclass
from schema import Schema, Optional
from Options import Range, OptionDict, PerGameCommonOptions

class JunkKeepPercentage(Range):
    """
    Exclude locations in worlds equal to this percentage
    of useless items they put into the multiworld.
    """
    rich_text_doc = True
    display_name = "Junk Keep Percentage"
    default = 75
    range_start = 0
    range_end = 100

class SlotExceptions(OptionDict):
    """
    Override `Junk Keep Percentage` for specific slots.
    """
    rich_text_doc = True
    display_name = "Slot Exceptions"
    schema = Schema({Optional(str): int})

@dataclass
class JunkKeeperOptions(PerGameCommonOptions):
    junk_keep_percentage: JunkKeepPercentage
    slot_exceptions: SlotExceptions
