"""Generated from Smithy shape ``com.amazonaws.proton#CompatibleEnvironmentTemplateInputList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_proton.types.compatible_environment_template_input

CompatibleEnvironmentTemplateInputList: TypeAlias = list[
    "capo_proton.types.compatible_environment_template_input.CompatibleEnvironmentTemplateInput"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: CompatibleEnvironmentTemplateInputList) -> list:
    import capo_proton.types.compatible_environment_template_input

    out: list = []
    for item in value:
        out.append(
            capo_proton.types.compatible_environment_template_input._serialize_aws_json_1_0(
                item
            )
        )
    return out
