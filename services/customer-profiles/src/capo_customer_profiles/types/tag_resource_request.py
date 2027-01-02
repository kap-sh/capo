"""Generated from Smithy shape ``com.amazonaws.customerprofiles#TagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_customer_profiles.types.tag_arn
    import capo_customer_profiles.types.tag_map


class TagResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_customer_profiles.types.tag_arn.TagArn"
    """<p>The ARN of the resource that you're adding tags to.</p>"""
    tags: "capo_customer_profiles.types.tag_map.TagMap"
    """<p>The tags used to organize, track, or control access for this resource.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TagResourceRequest) -> dict:
    out: dict = {}
    import capo_customer_profiles.types.tag_map

    out["tags"] = capo_customer_profiles.types.tag_map._serialize_json(value["tags"])
    return out
