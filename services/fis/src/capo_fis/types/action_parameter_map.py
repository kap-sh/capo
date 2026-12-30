"""Generated from Smithy shape ``com.amazonaws.fis#ActionParameterMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_fis.types.action_parameter
    import capo_fis.types.action_parameter_name

ActionParameterMap: TypeAlias = dict[
    "capo_fis.types.action_parameter_name.ActionParameterName",
    "capo_fis.types.action_parameter.ActionParameter",
]


# --- restJson1 ser/de ---
def deserialize_json(data: dict) -> ActionParameterMap:
    out: ActionParameterMap = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_fis.types.action_parameter

        out[key] = capo_fis.types.action_parameter.deserialize_json(value)
    return out
