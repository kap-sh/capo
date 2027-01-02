"""Generated from Smithy shape ``com.amazonaws.continuum#UpdateCollectorInput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_continuum.types.collector_id
    import capo_continuum.types.collector_name
    import capo_continuum.types.kubernetes_cluster_role_update


class UpdateCollectorInput(TypedDict, closed=True):
    collector_id: "capo_continuum.types.collector_id.CollectorId"
    """<p>The identifier of the collector.</p>"""
    name: NotRequired["capo_continuum.types.collector_name.CollectorName"]
    """<p>The name of the resource.</p>"""
    kubernetes_cluster_role: NotRequired[
        "capo_continuum.types.kubernetes_cluster_role_update.KubernetesClusterRoleUpdate"
    ]
    """<p>The kubernetes Cluster Role.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateCollectorInput) -> dict:
    out: dict = {}
    if "name" in value:
        out["name"] = value["name"]
    if "kubernetes_cluster_role" in value:
        import capo_continuum.types.kubernetes_cluster_role_update

        out["k8ClusterRole"] = (
            capo_continuum.types.kubernetes_cluster_role_update._serialize_json(
                value["kubernetes_cluster_role"]
            )
        )
    return out


def _redact_sensitive(value: UpdateCollectorInput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "kubernetes_cluster_role" in value:
        import capo_continuum.types.kubernetes_cluster_role_update

        out["kubernetes_cluster_role"] = (
            capo_continuum.types.kubernetes_cluster_role_update._redact_sensitive(
                value["kubernetes_cluster_role"]
            )
        )
    return out
