"""Generated from Smithy shape ``com.amazonaws.connectcases#UntagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_connectcases.types.arn
    import capo_connectcases.types.tag_key_list


class UntagResourceRequest(TypedDict, closed=True):
    arn: "capo_connectcases.types.arn.Arn"
    """<p>The Amazon Resource Name (ARN)</p>"""
    tag_keys: "capo_connectcases.types.tag_key_list.TagKeyList"
    """<p>List of tag keys.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UntagResourceRequest) -> dict:
    out: dict = {}
    return out
