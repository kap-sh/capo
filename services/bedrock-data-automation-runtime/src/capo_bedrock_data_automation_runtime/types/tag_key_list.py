"""Generated from Smithy shape ``com.amazonaws.bedrockdataautomationruntime#TagKeyList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_data_automation_runtime.types.tag_key

TagKeyList: TypeAlias = list[
    "capo_bedrock_data_automation_runtime.types.tag_key.TagKey"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TagKeyList) -> list:
    return list(value)
