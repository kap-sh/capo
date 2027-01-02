"""Generated from Smithy shape ``com.amazonaws.ram#PermissionArnAndTemplateParametersList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ram.types.permission_arn_and_template_parameters

PermissionArnAndTemplateParametersList: TypeAlias = list[
    "capo_ram.types.permission_arn_and_template_parameters.PermissionArnAndTemplateParameters"
]


# --- restJson1 ser/de ---
def _serialize_json(value: PermissionArnAndTemplateParametersList) -> list:
    import capo_ram.types.permission_arn_and_template_parameters

    out: list = []
    for item in value:
        out.append(
            capo_ram.types.permission_arn_and_template_parameters._serialize_json(item)
        )
    return out
