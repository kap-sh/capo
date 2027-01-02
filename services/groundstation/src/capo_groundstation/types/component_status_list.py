"""Generated from Smithy shape ``com.amazonaws.groundstation#ComponentStatusList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_groundstation.types.component_status_data

ComponentStatusList: TypeAlias = list[
    "capo_groundstation.types.component_status_data.ComponentStatusData"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ComponentStatusList) -> list:
    import capo_groundstation.types.component_status_data

    out: list = []
    for item in value:
        out.append(capo_groundstation.types.component_status_data._serialize_json(item))
    return out
