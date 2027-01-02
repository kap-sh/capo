"""Generated from Smithy shape ``com.amazonaws.eks#UpdateArgoCdConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eks.types.argo_cd_network_access_config_request
    import capo_eks.types.update_role_mappings


class UpdateArgoCdConfig(TypedDict, closed=True):
    rbac_role_mappings: NotRequired[
        "capo_eks.types.update_role_mappings.UpdateRoleMappings"
    ]
    """<p>Updated RBAC role mappings for the Argo CD capability. You can add, update, or remove role mappings.</p>"""
    network_access: NotRequired[
        "capo_eks.types.argo_cd_network_access_config_request.ArgoCdNetworkAccessConfigRequest"
    ]
    """<p>Updated network access configuration for the Argo CD capability's managed API server endpoint. You can add or remove VPC endpoint associations to control which VPCs have private access to the Argo CD server.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateArgoCdConfig) -> dict:
    out: dict = {}
    if "rbac_role_mappings" in value:
        import capo_eks.types.update_role_mappings

        out["rbacRoleMappings"] = capo_eks.types.update_role_mappings._serialize_json(
            value["rbac_role_mappings"]
        )
    if "network_access" in value:
        import capo_eks.types.argo_cd_network_access_config_request

        out["networkAccess"] = (
            capo_eks.types.argo_cd_network_access_config_request._serialize_json(
                value["network_access"]
            )
        )
    return out
