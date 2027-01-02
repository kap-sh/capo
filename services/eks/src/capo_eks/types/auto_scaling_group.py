"""Generated from Smithy shape ``com.amazonaws.eks#AutoScalingGroup``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eks.types.string


class AutoScalingGroup(TypedDict, closed=True):
    name: NotRequired["capo_eks.types.string.String"]
    """<p>The name of the Auto Scaling group associated with an Amazon EKS managed node group.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AutoScalingGroup:
    out: AutoScalingGroup = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    return out
