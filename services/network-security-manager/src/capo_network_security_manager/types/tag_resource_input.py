"""Generated from Smithy shape ``com.amazonaws.networksecuritymanager#TagResourceInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_network_security_manager.types.arn
    import capo_network_security_manager.types.tag_map


class TagResourceInput(TypedDict, closed=True):
    resource_arn: "capo_network_security_manager.types.arn.Arn"
    """<p>The ARN of the resource to tag. The ARN must not include a <code>:DRAFT</code> qualifier.</p>"""
    tags: "capo_network_security_manager.types.tag_map.TagMap"
    """<p>The tags to add to the resource.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TagResourceInput) -> dict:
    out: dict = {}
    import capo_network_security_manager.types.tag_map

    out["tags"] = capo_network_security_manager.types.tag_map._serialize_json(
        value["tags"]
    )
    return out
