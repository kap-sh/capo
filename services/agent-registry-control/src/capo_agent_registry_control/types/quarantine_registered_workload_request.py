"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#QuarantineRegisteredWorkloadRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_agent_registry_control.types.quarantine_action_reason
    import capo_agent_registry_control.types.record_identifier
    import capo_agent_registry_control.types.registry_identifier


class QuarantineRegisteredWorkloadRequest(TypedDict, closed=True):
    registry_id: (
        "capo_agent_registry_control.types.registry_identifier.RegistryIdentifier"
    )
    """<p>The identifier of the registry. You can specify:</p> <ul> <li> <p>The registry ARN.</p> </li> <li> <p>The registry ID.</p> </li> </ul>"""
    record_id: "capo_agent_registry_control.types.record_identifier.RecordIdentifier"
    """<p>The identifier of the registry record. You can specify:</p> <ul> <li> <p>The registry record ARN.</p> </li> <li> <p>The registry record ID.</p> </li> </ul>"""
    reason: "capo_agent_registry_control.types.quarantine_action_reason.QuarantineActionReason"
    """<p>The reason for quarantining the workload.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: QuarantineRegisteredWorkloadRequest) -> dict:
    out: dict = {}
    out["reason"] = value["reason"]
    return out


def deserialize_json(data: dict) -> QuarantineRegisteredWorkloadRequest:
    out: QuarantineRegisteredWorkloadRequest = {}  # type: ignore[typeddict-item]
    if data.get("registryId") is not None:
        out["registry_id"] = data["registryId"]
    else:
        out["registry_id"] = ""
    if data.get("recordId") is not None:
        out["record_id"] = data["recordId"]
    else:
        out["record_id"] = ""
    if data.get("reason") is not None:
        out["reason"] = data["reason"]
    else:
        out["reason"] = ""
    return out


def redact_sensitive(value: QuarantineRegisteredWorkloadRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "reason" in value:
        out["reason"] = "*** Sensitive Data Redacted ***"
    return out
