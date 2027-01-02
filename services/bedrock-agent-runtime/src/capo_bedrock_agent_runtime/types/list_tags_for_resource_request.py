"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#ListTagsForResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agent_runtime.types.taggable_resources_arn


class ListTagsForResourceRequest(TypedDict, closed=True):
    resource_arn: (
        "capo_bedrock_agent_runtime.types.taggable_resources_arn.TaggableResourcesArn"
    )
    """<p>The Amazon Resource Name (ARN) of the resource for which to list tags.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListTagsForResourceRequest) -> dict:
    out: dict = {}
    return out
