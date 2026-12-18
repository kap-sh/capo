"""Generated from Smithy shape ``com.amazonaws.backupsearch#UntagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_backupsearch.types.tag_keys


class UntagResourceRequest(TypedDict, closed=True):
    resource_arn: "str"
    """<p>The Amazon Resource Name (ARN) that uniquely identifies the resource where you want to remove tags.</p>"""
    tag_keys: "capo_backupsearch.types.tag_keys.TagKeys"
    """<p>This required parameter contains the tag keys you want to remove from the source.</p>"""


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
        import capo_backupsearch.types.tag_keys

        out["tag_keys"] = capo_backupsearch.types.tag_keys.deserialize_json(
            data["TagKeys"]
        )
    else:
        out["tag_keys"] = []
    return out
