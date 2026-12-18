"""Generated from Smithy shape ``com.amazonaws.mediaconnect#UntagGlobalResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconnect.types.__list_of_string


class UntagGlobalResourceRequest(TypedDict, closed=True):
    resource_arn: "str"
    """<p>The Amazon Resource Name (ARN) of the global resource to remove tags from.</p>"""
    tag_keys: NotRequired["capo_mediaconnect.types.__list_of_string.__listOfString"]
    """<p>The keys of the tags to remove from the global resource.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: UntagGlobalResourceRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> UntagGlobalResourceRequest:
    out: UntagGlobalResourceRequest = {}  # type: ignore[typeddict-item]
    if data.get("ResourceArn") is not None:
        out["resource_arn"] = data["ResourceArn"]
    else:
        out["resource_arn"] = ""
    if data.get("TagKeys") is not None:
        import capo_mediaconnect.types.__list_of_string

        out["tag_keys"] = capo_mediaconnect.types.__list_of_string.deserialize_json(
            data["TagKeys"]
        )
    return out
