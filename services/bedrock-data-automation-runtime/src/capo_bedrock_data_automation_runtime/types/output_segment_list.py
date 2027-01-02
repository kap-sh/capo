"""Generated from Smithy shape ``com.amazonaws.bedrockdataautomationruntime#OutputSegmentList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_data_automation_runtime.types.output_segment

OutputSegmentList: TypeAlias = list[
    "capo_bedrock_data_automation_runtime.types.output_segment.OutputSegment"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> OutputSegmentList:
    import capo_bedrock_data_automation_runtime.types.output_segment

    out: OutputSegmentList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bedrock_data_automation_runtime.types.output_segment._deserialize_aws_json_1_1(
                item
            )
        )
    return out
