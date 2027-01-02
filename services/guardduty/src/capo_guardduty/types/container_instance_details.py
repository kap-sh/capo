"""Generated from Smithy shape ``com.amazonaws.guardduty#ContainerInstanceDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.long


class ContainerInstanceDetails(TypedDict, closed=True):
    covered_container_instances: NotRequired["capo_guardduty.types.long.Long"]
    """<p>Represents the nodes in the Amazon ECS cluster that has a <code>HEALTHY</code> coverage status.</p>"""
    compatible_container_instances: NotRequired["capo_guardduty.types.long.Long"]
    """<p>Represents total number of nodes in the Amazon ECS cluster.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ContainerInstanceDetails:
    out: ContainerInstanceDetails = {}  # type: ignore[typeddict-item]
    if data.get("coveredContainerInstances") is not None:
        out["covered_container_instances"] = data["coveredContainerInstances"]
    if data.get("compatibleContainerInstances") is not None:
        out["compatible_container_instances"] = data["compatibleContainerInstances"]
    return out
