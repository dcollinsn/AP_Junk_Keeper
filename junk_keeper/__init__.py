from typing import NamedTuple
from worlds.AutoWorld import World, WebWorld
from BaseClasses import Item, Location, LocationProgressType, Tutorial
from .options import JunkKeeperOptions


PRIORITY = LocationProgressType.PRIORITY
EXCLUDED = LocationProgressType.EXCLUDED


class SlotInfo(NamedTuple):
    name: str
    unplaced_items: list[Item]
    unfilled_locations: list[Location]


class JunkKeeperWebWorld(WebWorld):
    tutorials = [
        Tutorial(
            "Multiworld Setup Guide",
            "A guide to setting up Junk Keeper for MultiWorld.",
            "English",
            "setup_en.md",
            "setup/en",
            ["threeandthree"]),
    ]


class JunkKeeperWorld(World):
    """
    Exclude locations in worlds equal to a percentage
    of useless items they put into the multiworld.
    """

    game = "Junk Keeper"
    web = JunkKeeperWebWorld()
    options_dataclass = JunkKeeperOptions
    options: JunkKeeperOptions

    item_name_to_id = {"Nothing": 10}
    location_name_to_id = {"Nowhere": 10}

    def pre_fill(self):
        base_keep_percentage = self.options.junk_keep_percentage.value
        slot_exceptions = self.options.slot_exceptions.value

        slot_infos: dict[int, SlotInfo] = {}
        for slot, name in self.multiworld.player_name.items():
            slot_infos[slot] = SlotInfo(name, [], [])
        
        for item in self.multiworld.get_items():
            if item.location:
                continue
            slot_infos[item.player].unplaced_items.append(item)

        for location in self.multiworld.get_unfilled_locations():
            slot_infos[location.player].unfilled_locations.append(location)

        for info in slot_infos.values():
            keep_rate = slot_exceptions.get(info.name, base_keep_percentage) / 100
            excludable_item_count = sum(1 for item in info.unplaced_items if item.excludable)
            target_exclusions = int(excludable_item_count * keep_rate)
            max_exclusions = sum(1 for location in info.unfilled_locations if location.progress_type != PRIORITY)
            already_excluded = sum(1 for location in info.unfilled_locations if location.progress_type == EXCLUDED)
            can_be_excluded = [
                location
                for location in info.unfilled_locations
                if location.progress_type not in (PRIORITY, EXCLUDED)
            ]
            self.random.shuffle(can_be_excluded)
            for i in range(min(target_exclusions, max_exclusions) - already_excluded):
                can_be_excluded[i].progress_type = EXCLUDED
