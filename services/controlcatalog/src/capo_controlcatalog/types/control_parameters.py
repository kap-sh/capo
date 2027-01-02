"""Generated from Smithy shape ``com.amazonaws.controlcatalog#ControlParameters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_controlcatalog.types.control_parameter

ControlParameters: TypeAlias = list[
    "capo_controlcatalog.types.control_parameter.ControlParameter"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ControlParameters:
    import capo_controlcatalog.types.control_parameter

    out: ControlParameters = []
    for item in data:
        if item is None:
            continue
        out.append(capo_controlcatalog.types.control_parameter._deserialize_json(item))
    return out
