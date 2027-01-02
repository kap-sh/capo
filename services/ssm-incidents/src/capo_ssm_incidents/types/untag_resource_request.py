"""Generated from Smithy shape ``com.amazonaws.ssmincidents#UntagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_ssm_incidents.types.tag_key_list


class UntagResourceRequest(TypedDict, closed=True):
    resource_arn: "str"
    """<p>The Amazon Resource Name (ARN) of the response plan you're removing a tag from.</p>"""
    tag_keys: "capo_ssm_incidents.types.tag_key_list.TagKeyList"
    """<p>The name of the tag to remove from the response plan.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UntagResourceRequest) -> dict:
    out: dict = {}
    return out
