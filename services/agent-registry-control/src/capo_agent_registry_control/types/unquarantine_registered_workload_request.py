"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#UnquarantineRegisteredWorkloadRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_agent_registry_control.types.record_identifier
    import capo_agent_registry_control.types.registry_identifier


class UnquarantineRegisteredWorkloadRequest(TypedDict, closed=True):
    registry_id: (
        "capo_agent_registry_control.types.registry_identifier.RegistryIdentifier"
    )
    """<p>The identifier of the registry. You can specify:</p> <ul> <li> <p>The registry ARN.</p> </li> <li> <p>The registry ID.</p> </li> </ul>"""
    record_id: "capo_agent_registry_control.types.record_identifier.RecordIdentifier"
    """<p>The identifier of the registry record. You can specify:</p> <ul> <li> <p>The registry record ARN.</p> </li> <li> <p>The registry record ID.</p> </li> </ul>"""


# --- restJson1 ser/de ---
def serialize_json(value: UnquarantineRegisteredWorkloadRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> UnquarantineRegisteredWorkloadRequest:
    out: UnquarantineRegisteredWorkloadRequest = {}  # type: ignore[typeddict-item]
    if data.get("registryId") is not None:
        out["registry_id"] = data["registryId"]
    else:
        out["registry_id"] = ""
    if data.get("recordId") is not None:
        out["record_id"] = data["recordId"]
    else:
        out["record_id"] = ""
    return out
