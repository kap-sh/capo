"""Generated from Smithy shape ``com.amazonaws.eks#AccessConfigResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eks.types.authentication_mode
    import capo_eks.types.boxed_boolean


class AccessConfigResponse(TypedDict, closed=True):
    bootstrap_cluster_creator_admin_permissions: NotRequired[
        "capo_eks.types.boxed_boolean.BoxedBoolean"
    ]
    """<p>Specifies whether or not the cluster creator IAM principal was set as a cluster admin access entry during cluster creation time.</p>"""
    authentication_mode: NotRequired[
        "capo_eks.types.authentication_mode.AuthenticationMode"
    ]
    """<p>The current authentication mode of the cluster.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AccessConfigResponse:
    out: AccessConfigResponse = {}  # type: ignore[typeddict-item]
    if data.get("bootstrapClusterCreatorAdminPermissions") is not None:
        out["bootstrap_cluster_creator_admin_permissions"] = data[
            "bootstrapClusterCreatorAdminPermissions"
        ]
    if data.get("authenticationMode") is not None:
        import capo_eks.types.authentication_mode

        out["authentication_mode"] = (
            capo_eks.types.authentication_mode._deserialize_json(
                data["authenticationMode"]
            )
        )
    return out
