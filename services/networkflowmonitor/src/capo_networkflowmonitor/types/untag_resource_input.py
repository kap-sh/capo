"""Generated from Smithy shape ``com.amazonaws.networkflowmonitor#UntagResourceInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_networkflowmonitor.types.arn
    import capo_networkflowmonitor.types.tag_key_list


class UntagResourceInput(TypedDict, closed=True):
    resource_arn: "capo_networkflowmonitor.types.arn.Arn"
    """<p>The Amazon Resource Name (ARN) of the resource.</p>"""
    tag_keys: "capo_networkflowmonitor.types.tag_key_list.TagKeyList"
    """<p>Keys that you specified when you tagged a resource.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UntagResourceInput) -> dict:
    out: dict = {}
    return out
