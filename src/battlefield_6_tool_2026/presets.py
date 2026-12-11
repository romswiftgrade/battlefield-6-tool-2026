"""Named sample presets. Values are examples for the write-up."""

PRESETS = {
    'Aimbot': 'Battlefield 6 entry called Aimbot.',
    'ESP': 'Preset ESP on the Battlefield 6 page.',
    'Vehicle List': 'Vehicle List for Battlefield 6.',
}


def names():
    return list(PRESETS)


def get(name):
    return PRESETS[name]
# hp3f-274c
