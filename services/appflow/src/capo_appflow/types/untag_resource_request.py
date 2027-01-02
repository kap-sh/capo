"""Generated from Smithy shape ``com.amazonaws.appflow#UntagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_appflow.types.arn
    import capo_appflow.types.tag_key_list


class UntagResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_appflow.types.arn.ARN"
    """<p> The Amazon Resource Name (ARN) of the flow that you want to untag. </p>"""
    tag_keys: "capo_appflow.types.tag_key_list.TagKeyList"
    """<p> The tag keys associated with the tag that you want to remove from your flow. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UntagResourceRequest) -> dict:
    out: dict = {}
    return out
