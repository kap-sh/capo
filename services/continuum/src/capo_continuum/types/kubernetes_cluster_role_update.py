"""Generated from Smithy shape ``com.amazonaws.continuum#KubernetesClusterRoleUpdate``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_continuum.errors import SerializationError
from capo_continuum.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_continuum.types.kubernetes_cluster_role_configuration
    import capo_continuum.types.remove_kubernetes_cluster_role


class KubernetesClusterRoleUpdateSetMember(TypedDict, closed=True):
    set: "capo_continuum.types.kubernetes_cluster_role_configuration.KubernetesClusterRoleConfiguration"


class KubernetesClusterRoleUpdateRemoveMember(TypedDict, closed=True):
    remove: "capo_continuum.types.remove_kubernetes_cluster_role.RemoveKubernetesClusterRole"


KubernetesClusterRoleUpdate: TypeAlias = (
    KubernetesClusterRoleUpdateSetMember
    | KubernetesClusterRoleUpdateRemoveMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: KubernetesClusterRoleUpdate) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"KubernetesClusterRoleUpdate: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "set" in value:
        import capo_continuum.types.kubernetes_cluster_role_configuration

        return {
            "set": capo_continuum.types.kubernetes_cluster_role_configuration._serialize_json(
                value["set"]
            )
        }
    elif "remove" in value:
        import capo_continuum.types.remove_kubernetes_cluster_role

        return {
            "remove": capo_continuum.types.remove_kubernetes_cluster_role._serialize_json(
                value["remove"]
            )
        }
    else:
        raise SerializationError("KubernetesClusterRoleUpdate: no variant present")


def _redact_sensitive(value: KubernetesClusterRoleUpdate) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "set" in value:
        import capo_continuum.types.kubernetes_cluster_role_configuration

        out["set"] = (
            capo_continuum.types.kubernetes_cluster_role_configuration._redact_sensitive(
                value["set"]
            )
        )
    return out
