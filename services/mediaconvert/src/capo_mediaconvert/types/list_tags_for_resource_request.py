"""Generated from Smithy shape ``com.amazonaws.mediaconvert#ListTagsForResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_mediaconvert.types.__string


class ListTagsForResourceRequest(TypedDict, closed=True):
    arn: "capo_mediaconvert.types.__string.__string"
    """The Amazon Resource Name (ARN) of the resource that you want to list tags for. To get the ARN, send a GET request with the resource name."""


# --- restJson1 ser/de ---
def _serialize_json(value: ListTagsForResourceRequest) -> dict:
    out: dict = {}
    return out
