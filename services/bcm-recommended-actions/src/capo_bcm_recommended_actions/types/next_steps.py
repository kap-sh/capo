"""Generated from Smithy shape ``com.amazonaws.bcmrecommendedactions#NextSteps``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bcm_recommended_actions.types.next_step

NextSteps: TypeAlias = list["capo_bcm_recommended_actions.types.next_step.NextStep"]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> NextSteps:
    return [item for item in data if item is not None]
