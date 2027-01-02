"""Generated from Smithy shape ``com.amazonaws.imagebuilder#ResourceStateUpdateIncludeResources``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_imagebuilder.types.boolean


class ResourceStateUpdateIncludeResources(TypedDict, closed=True):
    amis: "capo_imagebuilder.types.boolean.Boolean"
    """<p>Specifies whether the lifecycle action should apply to distributed AMIs.</p>"""
    snapshots: "capo_imagebuilder.types.boolean.Boolean"
    """<p>Specifies whether the lifecycle action should apply to snapshots associated with distributed AMIs.</p>"""
    containers: "capo_imagebuilder.types.boolean.Boolean"
    """<p>Specifies whether the lifecycle action should apply to distributed containers.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ResourceStateUpdateIncludeResources) -> dict:
    out: dict = {}
    out["amis"] = value.get("amis", False)
    out["snapshots"] = value.get("snapshots", False)
    out["containers"] = value.get("containers", False)
    return out
