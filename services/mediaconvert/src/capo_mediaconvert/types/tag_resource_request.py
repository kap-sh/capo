"""Generated from Smithy shape ``com.amazonaws.mediaconvert#TagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconvert.types.__map_of__string
    import capo_mediaconvert.types.__string


class TagResourceRequest(TypedDict, closed=True):
    arn: NotRequired["capo_mediaconvert.types.__string.__string"]
    """The Amazon Resource Name (ARN) of the resource that you want to tag. To get the ARN, send a GET request with the resource name."""
    tags: NotRequired["capo_mediaconvert.types.__map_of__string.__mapOf__string"]
    """The tags that you want to add to the resource. You can tag resources with a key-value pair or with only a key."""


# --- restJson1 ser/de ---
def _serialize_json(value: TagResourceRequest) -> dict:
    out: dict = {}
    if "arn" in value:
        out["arn"] = value["arn"]
    if "tags" in value:
        import capo_mediaconvert.types.__map_of__string

        out["tags"] = capo_mediaconvert.types.__map_of__string._serialize_json(
            value["tags"]
        )
    return out
