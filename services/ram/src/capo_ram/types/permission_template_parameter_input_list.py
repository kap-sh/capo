"""Generated from Smithy shape ``com.amazonaws.ram#PermissionTemplateParameterInputList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ram.types.permission_template_parameter_input

PermissionTemplateParameterInputList: TypeAlias = list[
    "capo_ram.types.permission_template_parameter_input.PermissionTemplateParameterInput"
]


# --- restJson1 ser/de ---
def _serialize_json(value: PermissionTemplateParameterInputList) -> list:
    import capo_ram.types.permission_template_parameter_input

    out: list = []
    for item in value:
        out.append(
            capo_ram.types.permission_template_parameter_input._serialize_json(item)
        )
    return out
