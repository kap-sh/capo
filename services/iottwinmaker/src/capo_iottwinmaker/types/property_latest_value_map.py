"""Generated from Smithy shape ``com.amazonaws.iottwinmaker#PropertyLatestValueMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iottwinmaker.types.name
    import capo_iottwinmaker.types.property_latest_value

PropertyLatestValueMap: TypeAlias = dict[
    "capo_iottwinmaker.types.name.Name",
    "capo_iottwinmaker.types.property_latest_value.PropertyLatestValue",
]


# --- restJson1 ser/de ---
def deserialize_json(data: dict) -> PropertyLatestValueMap:
    out: PropertyLatestValueMap = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_iottwinmaker.types.property_latest_value

        out[key] = capo_iottwinmaker.types.property_latest_value.deserialize_json(value)
    return out
