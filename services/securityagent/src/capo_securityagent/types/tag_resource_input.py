"""Generated from Smithy shape ``com.amazonaws.securityagent#TagResourceInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_securityagent.types.resource_arn
    import capo_securityagent.types.tag_map


class TagResourceInput(TypedDict, closed=True):
    resource_arn: "capo_securityagent.types.resource_arn.ResourceArn"
    """<p>The Amazon Resource Name (ARN) of the resource to tag.</p>"""
    tags: "capo_securityagent.types.tag_map.TagMap"
    """<p>The tags to add to the resource.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TagResourceInput) -> dict:
    out: dict = {}
    import capo_securityagent.types.tag_map

    out["tags"] = capo_securityagent.types.tag_map._serialize_json(value["tags"])
    return out
