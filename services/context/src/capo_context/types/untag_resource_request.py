"""Generated from Smithy shape ``com.amazonaws.context#UntagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_context.types.tag_key_list
    import capo_context.types.taggable_resource_arn


class UntagResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_context.types.taggable_resource_arn.TaggableResourceArn"
    """<p>The ARN of the resource to untag.</p>"""
    tag_keys: "capo_context.types.tag_key_list.TagKeyList"
    """<p>The keys of the tags to remove, 1–200 per request.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: UntagResourceRequest) -> dict:
    out: dict = {}
    out["resourceArn"] = value["resource_arn"]
    import capo_context.types.tag_key_list

    out["tagKeys"] = capo_context.types.tag_key_list.serialize_cbor(value["tag_keys"])
    return out


def deserialize_cbor(data: dict) -> UntagResourceRequest:
    out: UntagResourceRequest = {}  # type: ignore[typeddict-item]
    if data.get("resourceArn") is not None:
        out["resource_arn"] = data["resourceArn"]
    else:
        out["resource_arn"] = ""
    if data.get("tagKeys") is not None:
        import capo_context.types.tag_key_list

        out["tag_keys"] = capo_context.types.tag_key_list.deserialize_cbor(
            data["tagKeys"]
        )
    else:
        out["tag_keys"] = []
    return out
