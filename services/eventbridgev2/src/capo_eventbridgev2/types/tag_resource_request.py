"""Generated from Smithy shape ``com.amazonaws.eventbridgev2#TagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_eventbridgev2.types.tag_map
    import capo_eventbridgev2.types.taggable_resource_arn


class TagResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_eventbridgev2.types.taggable_resource_arn.TaggableResourceArn"
    """<p>ARN for an EventBridge resource that supports tagging: event buses, subscribers, and event sources.</p>"""
    tags: "capo_eventbridgev2.types.tag_map.TagMap"
    """<p>Tags attached to a resource, as key-value pairs.</p>"""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: TagResourceRequest) -> dict:
    out: dict = {}
    out["ResourceArn"] = value["resource_arn"]
    import capo_eventbridgev2.types.tag_map

    out["Tags"] = capo_eventbridgev2.types.tag_map._serialize_cbor(value["tags"])
    return out
