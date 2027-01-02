"""Generated from Smithy shape ``com.amazonaws.continuum#CreateCollectorInput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_continuum.types.collector_client_token
    import capo_continuum.types.collector_type
    import capo_continuum.types.kubernetes_cluster_role_configuration
    import capo_continuum.types.tag_map


class CreateCollectorInput(TypedDict, closed=True):
    type: NotRequired["capo_continuum.types.collector_type.CollectorType"]
    """<p>The type.</p>"""
    kubernetes_cluster_role: NotRequired[
        "capo_continuum.types.kubernetes_cluster_role_configuration.KubernetesClusterRoleConfiguration"
    ]
    """<p>The kubernetes Cluster Role.</p>"""
    client_token: NotRequired[
        "capo_continuum.types.collector_client_token.CollectorClientToken"
    ]
    """<p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>"""
    tags: NotRequired["capo_continuum.types.tag_map.TagMap"]
    """Tags to add to the Collector when it is created."""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateCollectorInput) -> dict:
    out: dict = {}
    if "type" in value:
        import capo_continuum.types.collector_type

        out["type"] = capo_continuum.types.collector_type._serialize_json(value["type"])
    if "kubernetes_cluster_role" in value:
        import capo_continuum.types.kubernetes_cluster_role_configuration

        out["k8ClusterRole"] = (
            capo_continuum.types.kubernetes_cluster_role_configuration._serialize_json(
                value["kubernetes_cluster_role"]
            )
        )
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    if "tags" in value:
        import capo_continuum.types.tag_map

        out["tags"] = capo_continuum.types.tag_map._serialize_json(value["tags"])
    return out


def _redact_sensitive(value: CreateCollectorInput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "kubernetes_cluster_role" in value:
        import capo_continuum.types.kubernetes_cluster_role_configuration

        out["kubernetes_cluster_role"] = (
            capo_continuum.types.kubernetes_cluster_role_configuration._redact_sensitive(
                value["kubernetes_cluster_role"]
            )
        )
    return out
