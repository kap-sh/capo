"""Generated from Smithy shape ``com.amazonaws.qapps#UntagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_qapps.types.amazon_resource_name
    import capo_qapps.types.tag_keys


class UntagResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_qapps.types.amazon_resource_name.AmazonResourceName"
    """<p>The Amazon Resource Name (ARN) of the resource to disassociate the tag from.</p>"""
    tag_keys: "capo_qapps.types.tag_keys.TagKeys"
    """<p>The keys of the tags to disassociate from the resource.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: UntagResourceRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> UntagResourceRequest:
    out: UntagResourceRequest = {}  # type: ignore[typeddict-item]
    if data.get("resourceARN") is not None:
        out["resource_arn"] = data["resourceARN"]
    else:
        out["resource_arn"] = ""
    if data.get("tagKeys") is not None:
        import capo_qapps.types.tag_keys

        out["tag_keys"] = capo_qapps.types.tag_keys.deserialize_json(data["tagKeys"])
    else:
        out["tag_keys"] = []
    return out
