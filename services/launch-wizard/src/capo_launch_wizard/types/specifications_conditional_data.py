"""Generated from Smithy shape ``com.amazonaws.launchwizard#SpecificationsConditionalData``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_launch_wizard.types.deployment_conditional_field

SpecificationsConditionalData: TypeAlias = list[
    "capo_launch_wizard.types.deployment_conditional_field.DeploymentConditionalField"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SpecificationsConditionalData:
    import capo_launch_wizard.types.deployment_conditional_field

    out: SpecificationsConditionalData = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_launch_wizard.types.deployment_conditional_field._deserialize_json(
                item
            )
        )
    return out
