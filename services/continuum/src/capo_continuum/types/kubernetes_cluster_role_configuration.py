"""Generated from Smithy shape ``com.amazonaws.continuum#KubernetesClusterRoleConfiguration``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_continuum.types.kubernetes_cluster_external_id
    import capo_continuum.types.kubernetes_cluster_role_arn


class KubernetesClusterRoleConfiguration(TypedDict, closed=True):
    role_arn: (
        "capo_continuum.types.kubernetes_cluster_role_arn.KubernetesClusterRoleArn"
    )
    """<p>The Amazon Resource Name (ARN) of the role.</p>"""
    external_id: NotRequired[
        "capo_continuum.types.kubernetes_cluster_external_id.KubernetesClusterExternalId"
    ]
    """<p>The identifier of the external.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: KubernetesClusterRoleConfiguration) -> dict:
    out: dict = {}
    out["roleArn"] = value["role_arn"]
    if "external_id" in value:
        out["externalId"] = value["external_id"]
    return out


def _redact_sensitive(value: KubernetesClusterRoleConfiguration) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "external_id" in value:
        out["external_id"] = "*** Sensitive Data Redacted ***"
    return out
