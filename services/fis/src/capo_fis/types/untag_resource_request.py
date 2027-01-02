"""Generated from Smithy shape ``com.amazonaws.fis#UntagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fis.types.resource_arn
    import capo_fis.types.tag_key_list


class UntagResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_fis.types.resource_arn.ResourceArn"
    """<p>The Amazon Resource Name (ARN) of the resource.</p>"""
    tag_keys: NotRequired["capo_fis.types.tag_key_list.TagKeyList"]
    """<p>The tag keys to remove.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UntagResourceRequest) -> dict:
    out: dict = {}
    return out
