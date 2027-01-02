"""Generated from Smithy shape ``com.amazonaws.accessanalyzer#TrailPropertiesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_accessanalyzer.types.trail_properties

TrailPropertiesList: TypeAlias = list[
    "capo_accessanalyzer.types.trail_properties.TrailProperties"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> TrailPropertiesList:
    import capo_accessanalyzer.types.trail_properties

    out: TrailPropertiesList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_accessanalyzer.types.trail_properties._deserialize_json(item))
    return out
