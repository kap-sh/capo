"""Generated from Smithy shape ``com.amazonaws.workspacesinstances#InstanceMaintenanceOptionsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workspaces_instances.types.auto_recovery_enum


class InstanceMaintenanceOptionsRequest(TypedDict, closed=True):
    auto_recovery: NotRequired[
        "capo_workspaces_instances.types.auto_recovery_enum.AutoRecoveryEnum"
    ]
    """<p>Enables or disables automatic instance recovery.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: InstanceMaintenanceOptionsRequest) -> dict:
    out: dict = {}
    if "auto_recovery" in value:
        import capo_workspaces_instances.types.auto_recovery_enum

        out["AutoRecovery"] = (
            capo_workspaces_instances.types.auto_recovery_enum._serialize_aws_json_1_0(
                value["auto_recovery"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: InstanceMaintenanceOptionsRequest) -> dict:
    out: dict = {}
    if "auto_recovery" in value:
        import capo_workspaces_instances.types.auto_recovery_enum

        out["AutoRecovery"] = (
            capo_workspaces_instances.types.auto_recovery_enum._serialize_cbor(
                value["auto_recovery"]
            )
        )
    return out
