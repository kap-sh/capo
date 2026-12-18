"""Generated from Smithy shape ``com.amazonaws.mediapackagev2#UntagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_mediapackagev2.types.tag_arn
    import capo_mediapackagev2.types.tag_key_list


class UntagResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_mediapackagev2.types.tag_arn.TagArn"
    """<p>The ARN of the MediaPackage resource that you're removing tags from.</p>"""
    tag_keys: "capo_mediapackagev2.types.tag_key_list.TagKeyList"
    """<p>The list of tag keys to remove from the resource.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: UntagResourceRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> UntagResourceRequest:
    out: UntagResourceRequest = {}  # type: ignore[typeddict-item]
    if data.get("ResourceArn") is not None:
        out["resource_arn"] = data["ResourceArn"]
    else:
        out["resource_arn"] = ""
    if data.get("TagKeys") is not None:
        import capo_mediapackagev2.types.tag_key_list

        out["tag_keys"] = capo_mediapackagev2.types.tag_key_list.deserialize_json(
            data["TagKeys"]
        )
    else:
        out["tag_keys"] = []
    return out
