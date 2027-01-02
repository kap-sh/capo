"""Generated from Smithy shape ``com.amazonaws.mediapackage#UntagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediapackage.types.__list_of__string
    import capo_mediapackage.types.__string


class UntagResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_mediapackage.types.__string.__string"
    tag_keys: NotRequired["capo_mediapackage.types.__list_of__string.__listOf__string"]
    """The key(s) of tag to be deleted"""


# --- restJson1 ser/de ---
def _serialize_json(value: UntagResourceRequest) -> dict:
    out: dict = {}
    return out
