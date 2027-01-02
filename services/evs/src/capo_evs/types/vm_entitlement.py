"""Generated from Smithy shape ``com.amazonaws.evs#VmEntitlement``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_evs.types.connector_id
    import capo_evs.types.entitlement_status
    import capo_evs.types.entitlement_type
    import capo_evs.types.environment_id
    import capo_evs.types.error_detail
    import capo_evs.types.vm_id
    import capo_evs.types.vm_name


class VmEntitlement(TypedDict, closed=True):
    vm_id: NotRequired["capo_evs.types.vm_id.VmId"]
    """<p>The unique ID of the virtual machine.</p>"""
    environment_id: NotRequired["capo_evs.types.environment_id.EnvironmentId"]
    """<p>The unique ID of the environment.</p>"""
    connector_id: NotRequired["capo_evs.types.connector_id.ConnectorId"]
    """<p>The unique ID of the connector associated with the entitlement.</p>"""
    vm_name: NotRequired["capo_evs.types.vm_name.VmName"]
    """<p>The name of the virtual machine.</p>"""
    type: NotRequired["capo_evs.types.entitlement_type.EntitlementType"]
    """<p>The type of entitlement.</p>"""
    status: NotRequired["capo_evs.types.entitlement_status.EntitlementStatus"]
    """<p>The status of the entitlement.</p>"""
    last_synced_at: NotRequired["datetime.datetime"]
    """<p>The date and time that the entitlement was last synced.</p>"""
    started_at: NotRequired["datetime.datetime"]
    """<p>The date and time that the entitlement started.</p>"""
    stopped_at: NotRequired["datetime.datetime"]
    """<p>The date and time that the entitlement stopped.</p>"""
    error_detail: NotRequired["capo_evs.types.error_detail.ErrorDetail"]
    """<p>The error details associated with the entitlement, if applicable.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> VmEntitlement:
    out: VmEntitlement = {}  # type: ignore[typeddict-item]
    if data.get("vmId") is not None:
        out["vm_id"] = data["vmId"]
    if data.get("environmentId") is not None:
        out["environment_id"] = data["environmentId"]
    if data.get("connectorId") is not None:
        out["connector_id"] = data["connectorId"]
    if data.get("vmName") is not None:
        out["vm_name"] = data["vmName"]
    if data.get("type") is not None:
        import capo_evs.types.entitlement_type

        out["type"] = capo_evs.types.entitlement_type._deserialize_aws_json_1_0(
            data["type"]
        )
    if data.get("status") is not None:
        import capo_evs.types.entitlement_status

        out["status"] = capo_evs.types.entitlement_status._deserialize_aws_json_1_0(
            data["status"]
        )
    if data.get("lastSyncedAt") is not None:
        import capo_evs.types._prelude.timestamp

        out["last_synced_at"] = (
            capo_evs.types._prelude.timestamp._deserialize_aws_json_1_0(
                data["lastSyncedAt"]
            )
        )
    if data.get("startedAt") is not None:
        import capo_evs.types._prelude.timestamp

        out["started_at"] = capo_evs.types._prelude.timestamp._deserialize_aws_json_1_0(
            data["startedAt"]
        )
    if data.get("stoppedAt") is not None:
        import capo_evs.types._prelude.timestamp

        out["stopped_at"] = capo_evs.types._prelude.timestamp._deserialize_aws_json_1_0(
            data["stoppedAt"]
        )
    if data.get("errorDetail") is not None:
        import capo_evs.types.error_detail

        out["error_detail"] = capo_evs.types.error_detail._deserialize_aws_json_1_0(
            data["errorDetail"]
        )
    return out
