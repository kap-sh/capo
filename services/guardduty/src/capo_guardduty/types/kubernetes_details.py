"""Generated from Smithy shape ``com.amazonaws.guardduty#KubernetesDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.kubernetes_user_details
    import capo_guardduty.types.kubernetes_workload_details


class KubernetesDetails(TypedDict, closed=True):
    kubernetes_user_details: NotRequired[
        "capo_guardduty.types.kubernetes_user_details.KubernetesUserDetails"
    ]
    """<p>Details about the Kubernetes user involved in a Kubernetes finding.</p>"""
    kubernetes_workload_details: NotRequired[
        "capo_guardduty.types.kubernetes_workload_details.KubernetesWorkloadDetails"
    ]
    """<p>Details about the Kubernetes workload involved in a Kubernetes finding.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> KubernetesDetails:
    out: KubernetesDetails = {}  # type: ignore[typeddict-item]
    if data.get("kubernetesUserDetails") is not None:
        import capo_guardduty.types.kubernetes_user_details

        out["kubernetes_user_details"] = (
            capo_guardduty.types.kubernetes_user_details._deserialize_json(
                data["kubernetesUserDetails"]
            )
        )
    if data.get("kubernetesWorkloadDetails") is not None:
        import capo_guardduty.types.kubernetes_workload_details

        out["kubernetes_workload_details"] = (
            capo_guardduty.types.kubernetes_workload_details._deserialize_json(
                data["kubernetesWorkloadDetails"]
            )
        )
    return out
