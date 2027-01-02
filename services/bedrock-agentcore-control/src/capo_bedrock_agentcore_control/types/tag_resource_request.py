"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#TagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.taggable_resources_arn
    import capo_bedrock_agentcore_control.types.tags_map


class TagResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_bedrock_agentcore_control.types.taggable_resources_arn.TaggableResourcesArn"
    """<p>The Amazon Resource Name (ARN) of the resource that you want to tag.</p>"""
    tags: "capo_bedrock_agentcore_control.types.tags_map.TagsMap"
    """<p>The tags to add to the resource. A tag is a key-value pair.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TagResourceRequest) -> dict:
    out: dict = {}
    import capo_bedrock_agentcore_control.types.tags_map

    out["tags"] = capo_bedrock_agentcore_control.types.tags_map._serialize_json(
        value["tags"]
    )
    return out
