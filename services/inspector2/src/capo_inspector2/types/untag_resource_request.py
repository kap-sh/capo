"""Generated from Smithy shape ``com.amazonaws.inspector2#UntagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_inspector2.types.arn
    import capo_inspector2.types.tag_key_list


class UntagResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_inspector2.types.arn.Arn"
    """<p>The Amazon Resource Name (ARN) for the resource to remove tags from.</p>"""
    tag_keys: "capo_inspector2.types.tag_key_list.TagKeyList"
    """<p>The tag keys to remove from the resource.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: UntagResourceRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> UntagResourceRequest:
    out: UntagResourceRequest = {}  # type: ignore[typeddict-item]
    if data.get("resourceArn") is not None:
        out["resource_arn"] = data["resourceArn"]
    else:
        out["resource_arn"] = ""
    if data.get("tagKeys") is not None:
        import capo_inspector2.types.tag_key_list

        out["tag_keys"] = capo_inspector2.types.tag_key_list.deserialize_json(
            data["tagKeys"]
        )
    else:
        out["tag_keys"] = []
    return out
