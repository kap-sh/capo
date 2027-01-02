"""Generated from Smithy shape ``com.amazonaws.appflow#PrivateConnectionProvisioningState``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appflow.types.private_connection_provisioning_failure_cause
    import capo_appflow.types.private_connection_provisioning_failure_message
    import capo_appflow.types.private_connection_provisioning_status


class PrivateConnectionProvisioningState(TypedDict, closed=True):
    status: NotRequired[
        "capo_appflow.types.private_connection_provisioning_status.PrivateConnectionProvisioningStatus"
    ]
    """<p> Specifies the private connection provisioning status. </p>"""
    failure_message: NotRequired[
        "capo_appflow.types.private_connection_provisioning_failure_message.PrivateConnectionProvisioningFailureMessage"
    ]
    """<p> Specifies the private connection provisioning failure reason. </p>"""
    failure_cause: NotRequired[
        "capo_appflow.types.private_connection_provisioning_failure_cause.PrivateConnectionProvisioningFailureCause"
    ]
    """<p> Specifies the private connection provisioning failure cause. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PrivateConnectionProvisioningState:
    out: PrivateConnectionProvisioningState = {}  # type: ignore[typeddict-item]
    if data.get("status") is not None:
        import capo_appflow.types.private_connection_provisioning_status

        out["status"] = (
            capo_appflow.types.private_connection_provisioning_status._deserialize_json(
                data["status"]
            )
        )
    if data.get("failureMessage") is not None:
        out["failure_message"] = data["failureMessage"]
    if data.get("failureCause") is not None:
        import capo_appflow.types.private_connection_provisioning_failure_cause

        out["failure_cause"] = (
            capo_appflow.types.private_connection_provisioning_failure_cause._deserialize_json(
                data["failureCause"]
            )
        )
    return out
