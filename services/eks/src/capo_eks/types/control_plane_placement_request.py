"""Generated from Smithy shape ``com.amazonaws.eks#ControlPlanePlacementRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eks.types.spread_level
    import capo_eks.types.string


class ControlPlanePlacementRequest(TypedDict, closed=True):
    group_name: NotRequired["capo_eks.types.string.String"]
    """<p>The name of the placement group for the Kubernetes control plane instances. This setting can't be changed after cluster creation. </p>"""
    spread_level: NotRequired["capo_eks.types.spread_level.SpreadLevel"]
    """<p>Optional parameter to specify the placement group spread level for control plane instances. If not provided, Amazon EKS will deploy control plane instances without a placement group.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ControlPlanePlacementRequest) -> dict:
    out: dict = {}
    if "group_name" in value:
        out["groupName"] = value["group_name"]
    if "spread_level" in value:
        import capo_eks.types.spread_level

        out["spreadLevel"] = capo_eks.types.spread_level._serialize_json(
            value["spread_level"]
        )
    return out
