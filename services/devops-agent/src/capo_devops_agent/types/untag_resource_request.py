"""Generated from Smithy shape ``com.amazonaws.devopsagent#UntagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_devops_agent.types.tag_key_list


class UntagResourceRequest(TypedDict, closed=True):
    resource_arn: "str"
    """<p>The ARN of the resource to untag.</p>"""
    tag_keys: "capo_devops_agent.types.tag_key_list.TagKeyList"
    """<p>Tag keys to remove.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UntagResourceRequest) -> dict:
    out: dict = {}
    return out
