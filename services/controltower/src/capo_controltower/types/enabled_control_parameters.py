"""Generated from Smithy shape ``com.amazonaws.controltower#EnabledControlParameters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_controltower.types.enabled_control_parameter

EnabledControlParameters: TypeAlias = list[
    "capo_controltower.types.enabled_control_parameter.EnabledControlParameter"
]


# --- restJson1 ser/de ---
def _serialize_json(value: EnabledControlParameters) -> list:
    import capo_controltower.types.enabled_control_parameter

    out: list = []
    for item in value:
        out.append(
            capo_controltower.types.enabled_control_parameter._serialize_json(item)
        )
    return out
