"""Generated from Smithy shape ``com.amazonaws.glue#BlueprintNames``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.orchestration_name_string

BlueprintNames: TypeAlias = list[
    "capo_glue.types.orchestration_name_string.OrchestrationNameString"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> BlueprintNames:
    return [item for item in data if item is not None]
