"""Generated from Smithy shape ``com.amazonaws.eks#CreateAccessConfigRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eks.types.authentication_mode
    import capo_eks.types.boxed_boolean


class CreateAccessConfigRequest(TypedDict, closed=True):
    bootstrap_cluster_creator_admin_permissions: NotRequired[
        "capo_eks.types.boxed_boolean.BoxedBoolean"
    ]
    """<p>Specifies whether or not the cluster creator IAM principal was set as a cluster admin access entry during cluster creation time. The default value is <code>true</code>.</p>"""
    authentication_mode: NotRequired[
        "capo_eks.types.authentication_mode.AuthenticationMode"
    ]
    """<p>The desired authentication mode for the cluster. If you create a cluster by using the EKS API, Amazon Web Services SDKs, or CloudFormation, the default is <code>CONFIG_MAP</code>. If you create the cluster by using the Amazon Web Services Management Console, the default value is <code>API_AND_CONFIG_MAP</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateAccessConfigRequest) -> dict:
    out: dict = {}
    if "bootstrap_cluster_creator_admin_permissions" in value:
        out["bootstrapClusterCreatorAdminPermissions"] = value[
            "bootstrap_cluster_creator_admin_permissions"
        ]
    if "authentication_mode" in value:
        import capo_eks.types.authentication_mode

        out["authenticationMode"] = capo_eks.types.authentication_mode._serialize_json(
            value["authentication_mode"]
        )
    return out
