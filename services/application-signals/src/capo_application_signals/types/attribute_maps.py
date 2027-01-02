"""Generated from Smithy shape ``com.amazonaws.applicationsignals#AttributeMaps``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_application_signals.types.attribute_map

AttributeMaps: TypeAlias = list[
    "capo_application_signals.types.attribute_map.AttributeMap"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AttributeMaps:
    import capo_application_signals.types.attribute_map

    out: AttributeMaps = []
    for item in data:
        if item is None:
            continue
        out.append(capo_application_signals.types.attribute_map._deserialize_json(item))
    return out
