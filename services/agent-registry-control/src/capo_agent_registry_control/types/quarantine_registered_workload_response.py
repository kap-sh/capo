"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#QuarantineRegisteredWorkloadResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_agent_registry_control.types.date_timestamp
    import capo_agent_registry_control.types.quarantine_action_reason
    import capo_agent_registry_control.types.quarantine_status
    import capo_agent_registry_control.types.registry_arn
    import capo_agent_registry_control.types.registry_record_arn
    import capo_agent_registry_control.types.registry_record_id


class QuarantineRegisteredWorkloadResponse(TypedDict, closed=True):
    registry_arn: "capo_agent_registry_control.types.registry_arn.RegistryArn"
    """<p>The ARN of the registry.</p>"""
    record_arn: (
        "capo_agent_registry_control.types.registry_record_arn.RegistryRecordArn"
    )
    """<p>The ARN of the registry record.</p>"""
    record_id: "capo_agent_registry_control.types.registry_record_id.RegistryRecordId"
    """<p>The ID of the registry record.</p>"""
    quarantine_status: (
        "capo_agent_registry_control.types.quarantine_status.QuarantineStatus"
    )
    """<p>The quarantine status of the record. Because the operation is asynchronous, this is <code>QUARANTINING</code>.</p>"""
    reason: "capo_agent_registry_control.types.quarantine_action_reason.QuarantineActionReason"
    """<p>The reason you provided for the quarantine.</p>"""
    quarantine_requested_at: (
        "capo_agent_registry_control.types.date_timestamp.DateTimestamp"
    )
    """<p>The timestamp when you requested the quarantine.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: QuarantineRegisteredWorkloadResponse) -> dict:
    out: dict = {}
    out["registryArn"] = value["registry_arn"]
    out["recordArn"] = value["record_arn"]
    out["recordId"] = value["record_id"]
    import capo_agent_registry_control.types.quarantine_status

    out["quarantineStatus"] = (
        capo_agent_registry_control.types.quarantine_status.serialize_json(
            value["quarantine_status"]
        )
    )
    out["reason"] = value["reason"]
    import capo_agent_registry_control.types.date_timestamp

    out["quarantineRequestedAt"] = (
        capo_agent_registry_control.types.date_timestamp.serialize_json(
            value["quarantine_requested_at"]
        )
    )
    return out


def deserialize_json(data: dict) -> QuarantineRegisteredWorkloadResponse:
    out: QuarantineRegisteredWorkloadResponse = {}  # type: ignore[typeddict-item]
    if data.get("registryArn") is not None:
        out["registry_arn"] = data["registryArn"]
    else:
        out["registry_arn"] = ""
    if data.get("recordArn") is not None:
        out["record_arn"] = data["recordArn"]
    else:
        out["record_arn"] = ""
    if data.get("recordId") is not None:
        out["record_id"] = data["recordId"]
    else:
        out["record_id"] = ""
    if data.get("quarantineStatus") is not None:
        import capo_agent_registry_control.types.quarantine_status

        out["quarantine_status"] = (
            capo_agent_registry_control.types.quarantine_status.deserialize_json(
                data["quarantineStatus"]
            )
        )
    else:
        import typing

        out["quarantine_status"] = typing.cast(
            "capo_agent_registry_control.types.quarantine_status.QuarantineStatus", ""
        )
    if data.get("reason") is not None:
        out["reason"] = data["reason"]
    else:
        out["reason"] = ""
    if data.get("quarantineRequestedAt") is not None:
        import capo_agent_registry_control.types.date_timestamp

        out["quarantine_requested_at"] = (
            capo_agent_registry_control.types.date_timestamp.deserialize_json(
                data["quarantineRequestedAt"]
            )
        )
    else:
        import datetime

        out["quarantine_requested_at"] = datetime.datetime.fromtimestamp(
            0, tz=datetime.timezone.utc
        )
    return out


def redact_sensitive(value: QuarantineRegisteredWorkloadResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "reason" in value:
        out["reason"] = "*** Sensitive Data Redacted ***"
    return out
