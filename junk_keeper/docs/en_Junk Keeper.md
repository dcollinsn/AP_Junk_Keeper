# Junk Keeper

This is a meta world. It modifies the generation of the multiworld and is not a game to be played.

*Junk Keeper* excludes locations in worlds equal to a percentage of *useless* items they put into the multiworld. If `junk_keep_percentage` is set to **75** (default), then if a world contributes **100** *useless* items to the item pool , **75** of its locations will be randomly excluded.

*Useless* items are items that are classified as neither *progression* nor *useful*.

Pre-placed items are not considered when counting useless items. If a location is set as priority, it cannot be randomly excluded.