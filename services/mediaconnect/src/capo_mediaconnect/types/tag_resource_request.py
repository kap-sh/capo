"""Generated from Smithy shape ``com.amazonaws.mediaconnect#TagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconnect.types.__map_of_string


class TagResourceRequest(TypedDict, closed=True):
    resource_arn: "str"
    """<p> The Amazon Resource Name (ARN) that identifies the MediaConnect resource to which to add tags.</p>"""
    tags: NotRequired["capo_mediaconnect.types.__map_of_string.__mapOfString"]
    """<p> A map from tag keys to values. Tag keys can have a maximum character length of 128 characters, and tag values can have a maximum length of 256 characters.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TagResourceRequest) -> dict:
    out: dict = {}
    if "tags" in value:
        import capo_mediaconnect.types.__map_of_string

        out["tags"] = capo_mediaconnect.types.__map_of_string._serialize_json(
            value["tags"]
        )
    return out
