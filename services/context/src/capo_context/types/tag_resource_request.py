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
def _serialize_cbor(value: TagResourceRequest) -> dict:
    out: dict = {}
    out["resourceArn"] = value["resource_arn"]
    import capo_context.types.tag_map

    out["tags"] = capo_context.types.tag_map._serialize_cbor(value["tags"])
    return out
