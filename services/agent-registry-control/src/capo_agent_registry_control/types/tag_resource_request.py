"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#TagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_agent_registry_control.types.resource_arn
    import capo_agent_registry_control.types.tags_map


class TagResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_agent_registry_control.types.resource_arn.ResourceArn"
    """<p>The Amazon Resource Name (ARN) of the resource to tag. Supported resources include registries and registry records.</p>"""
    tags: "capo_agent_registry_control.types.tags_map.TagsMap"
    """<p>The tags to apply to the resource, as a map of tag keys to tag values. Tag keys must be unique within the request.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TagResourceRequest) -> dict:
    out: dict = {}
    import capo_agent_registry_control.types.tags_map

    out["tags"] = capo_agent_registry_control.types.tags_map._serialize_json(
        value["tags"]
    )
    return out
