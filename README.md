# Junk Keeper (Archipelago Meta World)

This is a meta world. It modifies the generation of the multiworld and is not a game to be played.

*Junk Keeper* excludes locations in worlds equal to a percentage of *useless* items they put into the multiworld. If `junk_keep_percentage` is set to **75** (default), then if a world contributes **100** *useless* items to the item pool , **75** of its locations will be randomly excluded.

*Useless* items are items that are classified as neither *progression* nor *useful*.

Pre-placed items are not considered when counting useless items. If a location is set as priority, it cannot be randomly excluded.

## Example configuration

```yaml
Junk Keeper:

    # Sets the baseline rate for excluding locations based on
    # useless items contributed to the item pool.
    # At 75, there will be 75 locations excluded for every
    # 100 useless items contributed to the item pool.
    junk_keep_percentage: 75

    slot_exceptions:
        # Configuring a slot name here overrides the percentage
        # set in junk_keep_percentage. So in this case the
        # slot "some_slot_name" will have 90 locations excluded
        # for every useless item it contributes to the iem pool.
        some_slot_name: 90

        # Setting the percentage to zero means that no locations
        # will be excluded.
        some_other_slot: 0
```

## I only want to junk keep one slot

```yaml
Junk Keeper:
    junk_keep_percentage: 0
    slot_exceptions:
        that_slot: 75
```

## AI use disclosure

None used.