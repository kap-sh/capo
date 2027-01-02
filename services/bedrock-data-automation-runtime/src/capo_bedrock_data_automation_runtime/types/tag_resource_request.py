"""Generated from Smithy shape ``com.amazonaws.bedrockdataautomationruntime#TagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock_data_automation_runtime.types.tag_list
    import capo_bedrock_data_automation_runtime.types.taggable_resource_arn


class TagResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_bedrock_data_automation_runtime.types.taggable_resource_arn.TaggableResourceArn"
    tags: "capo_bedrock_data_automation_runtime.types.tag_list.TagList"


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TagResourceRequest) -> dict:
    out: dict = {}
    out["resourceARN"] = value["resource_arn"]
    import capo_bedrock_data_automation_runtime.types.tag_list

    out["tags"] = (
        capo_bedrock_data_automation_runtime.types.tag_list._serialize_aws_json_1_1(
            value["tags"]
        )
    )
    return out
