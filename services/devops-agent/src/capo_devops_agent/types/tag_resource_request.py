"""Generated from Smithy shape ``com.amazonaws.devopsagent#TagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_devops_agent.types.tags


class TagResourceRequest(TypedDict, closed=True):
    resource_arn: "str"
    """<p>The ARN of the resource to tag.</p>"""
    tags: "capo_devops_agent.types.tags.Tags"
    """<p>Tags to add to the resource.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TagResourceRequest) -> dict:
    out: dict = {}
    import capo_devops_agent.types.tags

    out["tags"] = capo_devops_agent.types.tags._serialize_json(value["tags"])
    return out
