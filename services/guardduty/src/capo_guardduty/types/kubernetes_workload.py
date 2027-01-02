"""Generated from Smithy shape ``com.amazonaws.guardduty#KubernetesWorkload``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.container_uids
    import capo_guardduty.types.kubernetes_resources_types
    import capo_guardduty.types.string


class KubernetesWorkload(TypedDict, closed=True):
    container_uids: NotRequired["capo_guardduty.types.container_uids.ContainerUids"]
    """<p>A list of unique identifiers for the containers that are part of the Kubernetes workload.</p>"""
    namespace: NotRequired["capo_guardduty.types.string.String"]
    """<p>The Kubernetes namespace in which the workload is running, providing logical isolation within the cluster.</p>"""
    kubernetes_resources_types: NotRequired[
        "capo_guardduty.types.kubernetes_resources_types.KubernetesResourcesTypes"
    ]
    """<p>The types of Kubernetes resources involved in the workload.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> KubernetesWorkload:
    out: KubernetesWorkload = {}  # type: ignore[typeddict-item]
    if data.get("containerUids") is not None:
        import capo_guardduty.types.container_uids

        out["container_uids"] = capo_guardduty.types.container_uids._deserialize_json(
            data["containerUids"]
        )
    if data.get("namespace") is not None:
        out["namespace"] = data["namespace"]
    if data.get("type") is not None:
        import capo_guardduty.types.kubernetes_resources_types

        out["kubernetes_resources_types"] = (
            capo_guardduty.types.kubernetes_resources_types._deserialize_json(
                data["type"]
            )
        )
    return out
