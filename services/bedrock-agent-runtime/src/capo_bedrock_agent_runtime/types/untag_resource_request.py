"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#UntagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agent_runtime.types.tag_key_list
    import capo_bedrock_agent_runtime.types.taggable_resources_arn


class UntagResourceRequest(TypedDict, closed=True):
    resource_arn: (
        "capo_bedrock_agent_runtime.types.taggable_resources_arn.TaggableResourcesArn"
    )
    """<p>The Amazon Resource Name (ARN) of the resource from which to remove tags.</p>"""
    tag_keys: "capo_bedrock_agent_runtime.types.tag_key_list.TagKeyList"
    """<p>A list of keys of the tags to remove from the resource.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UntagResourceRequest) -> dict:
    out: dict = {}
    return out
