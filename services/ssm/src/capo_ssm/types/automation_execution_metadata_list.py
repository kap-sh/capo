"""Generated from Smithy shape ``com.amazonaws.ssm#AutomationExecutionMetadataList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm.types.automation_execution_metadata

AutomationExecutionMetadataList: TypeAlias = list[
    "capo_ssm.types.automation_execution_metadata.AutomationExecutionMetadata"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AutomationExecutionMetadataList:
    import capo_ssm.types.automation_execution_metadata

    out: AutomationExecutionMetadataList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_ssm.types.automation_execution_metadata._deserialize_aws_json_1_1(item)
        )
    return out
