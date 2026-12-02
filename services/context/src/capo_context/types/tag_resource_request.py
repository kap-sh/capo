"""Generated from Smithy shape ``com.amazonaws.context#TagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_context.types.tag_map
    import capo_context.types.taggable_resource_arn


class TagResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_context.types.taggable_resource_arn.TaggableResourceArn"
    """<p>The ARN of the resource to tag.</p>"""
    tags: "capo_context.types.tag_map.TagMap"
    """<p>The tags to add, 1–200 per request. Keys must not start with <code>aws:</code>.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: TagResourceRequest) -> dict:
    out: dict = {}
    out["resourceArn"] = value["resource_arn"]
    import capo_context.types.tag_map

    out["tags"] = capo_context.types.tag_map.serialize_cbor(value["tags"])
    return out


def deserialize_cbor(data: dict) -> TagResourceRequest:
    out: TagResourceRequest = {}  # type: ignore[typeddict-item]
    if data.get("resourceArn") is not None:
        out["resource_arn"] = data["resourceArn"]
    else:
        out["resource_arn"] = ""
    if data.get("tags") is not None:
        import capo_context.types.tag_map

        out["tags"] = capo_context.types.tag_map.deserialize_cbor(data["tags"])
    else:
        out["tags"] = {}
    return out
