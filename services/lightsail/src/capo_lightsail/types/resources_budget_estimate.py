"""Generated from Smithy shape ``com.amazonaws.lightsail#ResourcesBudgetEstimate``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lightsail.types.resource_budget_estimate

ResourcesBudgetEstimate: TypeAlias = list[
    "capo_lightsail.types.resource_budget_estimate.ResourceBudgetEstimate"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ResourcesBudgetEstimate:
    import capo_lightsail.types.resource_budget_estimate

    out: ResourcesBudgetEstimate = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_lightsail.types.resource_budget_estimate._deserialize_aws_json_1_1(
                item
            )
        )
    return out
