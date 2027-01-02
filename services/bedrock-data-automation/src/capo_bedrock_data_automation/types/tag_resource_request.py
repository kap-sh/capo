"""Generated from Smithy shape ``com.amazonaws.bedrockdataautomation#TagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock_data_automation.types.tag_list
    import capo_bedrock_data_automation.types.taggable_resource_arn


class TagResourceRequest(TypedDict, closed=True):
    resource_arn: (
        "capo_bedrock_data_automation.types.taggable_resource_arn.TaggableResourceArn"
    )
    tags: "capo_bedrock_data_automation.types.tag_list.TagList"


# --- restJson1 ser/de ---
def _serialize_json(value: TagResourceRequest) -> dict:
    out: dict = {}
    out["resourceARN"] = value["resource_arn"]
    import capo_bedrock_data_automation.types.tag_list

    out["tags"] = capo_bedrock_data_automation.types.tag_list._serialize_json(
        value["tags"]
    )
    return out
