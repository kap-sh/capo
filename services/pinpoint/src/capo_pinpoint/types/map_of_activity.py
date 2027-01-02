"""Generated from Smithy shape ``com.amazonaws.pinpoint#MapOfActivity``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pinpoint.types.__string
    import capo_pinpoint.types.activity

MapOfActivity: TypeAlias = dict[
    "capo_pinpoint.types.__string.__string", "capo_pinpoint.types.activity.Activity"
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: MapOfActivity) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_pinpoint.types.activity

        out[key] = capo_pinpoint.types.activity._serialize_json(value)
    return out


def _deserialize_json(data: dict) -> MapOfActivity:
    out: MapOfActivity = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_pinpoint.types.activity

        out[key] = capo_pinpoint.types.activity._deserialize_json(value)
    return out
