"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#UnquarantineRegisteredWorkloadResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_agent_registry_control.types.quarantine_status
    import capo_agent_registry_control.types.registry_arn
    import capo_agent_registry_control.types.registry_record_arn
    import capo_agent_registry_control.types.registry_record_id


class UnquarantineRegisteredWorkloadResponse(TypedDict, closed=True):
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
    """<p>The quarantine status of the record. Because the operation is asynchronous, this is <code>UNQUARANTINING</code>.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: UnquarantineRegisteredWorkloadResponse) -> dict:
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
    return out


def deserialize_json(data: dict) -> UnquarantineRegisteredWorkloadResponse:
    out: UnquarantineRegisteredWorkloadResponse = {}  # type: ignore[typeddict-item]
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
    return out
