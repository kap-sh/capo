"""Generated from Smithy shape ``com.amazonaws.eks#ControlPlaneScalingConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eks.types.provisioned_control_plane_tier


class ControlPlaneScalingConfig(TypedDict, closed=True):
    tier: NotRequired[
        "capo_eks.types.provisioned_control_plane_tier.ProvisionedControlPlaneTier"
    ]
    """<p>The control plane scaling tier configuration. Available options are <code>standard</code>, <code>tier-xl</code>, <code>tier-2xl</code>, <code>tier-4xl, or tier-8xl</code>. For more information, see EKS Provisioned Control Plane in the Amazon EKS User Guide.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ControlPlaneScalingConfig) -> dict:
    out: dict = {}
    if "tier" in value:
        import capo_eks.types.provisioned_control_plane_tier

        out["tier"] = capo_eks.types.provisioned_control_plane_tier._serialize_json(
            value["tier"]
        )
    return out


def _deserialize_json(data: dict) -> ControlPlaneScalingConfig:
    out: ControlPlaneScalingConfig = {}  # type: ignore[typeddict-item]
    if data.get("tier") is not None:
        import capo_eks.types.provisioned_control_plane_tier

        out["tier"] = capo_eks.types.provisioned_control_plane_tier._deserialize_json(
            data["tier"]
        )
    return out
