"""Generated from Smithy shape ``com.amazonaws.mediaconnect#UntagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconnect.types.__list_of_string


class UntagResourceRequest(TypedDict, closed=True):
    resource_arn: "str"
    """<p> The Amazon Resource Name (ARN) of the resource that you want to untag. </p>"""
    tag_keys: NotRequired["capo_mediaconnect.types.__list_of_string.__listOfString"]
    """<p>The keys of the tags to be removed. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UntagResourceRequest) -> dict:
    out: dict = {}
    return out
