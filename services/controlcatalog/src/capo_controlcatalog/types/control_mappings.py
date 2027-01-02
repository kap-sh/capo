"""Generated from Smithy shape ``com.amazonaws.controlcatalog#ControlMappings``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_controlcatalog.types.control_mapping

ControlMappings: TypeAlias = list[
    "capo_controlcatalog.types.control_mapping.ControlMapping"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ControlMappings:
    import capo_controlcatalog.types.control_mapping

    out: ControlMappings = []
    for item in data:
        if item is None:
            continue
        out.append(capo_controlcatalog.types.control_mapping._deserialize_json(item))
    return out
