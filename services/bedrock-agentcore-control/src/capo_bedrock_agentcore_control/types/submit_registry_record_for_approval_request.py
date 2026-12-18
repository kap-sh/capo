"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#SubmitRegistryRecordForApprovalRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.record_identifier
    import capo_bedrock_agentcore_control.types.registry_identifier


class SubmitRegistryRecordForApprovalRequest(TypedDict, closed=True):
    registry_id: (
        "capo_bedrock_agentcore_control.types.registry_identifier.RegistryIdentifier"
    )
    """<p>The identifier of the registry containing the record. You can specify either the Amazon Resource Name (ARN) or the ID of the registry.</p>"""
    record_id: "capo_bedrock_agentcore_control.types.record_identifier.RecordIdentifier"
    """<p>The identifier of the registry record to submit for approval. You can specify either the Amazon Resource Name (ARN) or the ID of the record.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: SubmitRegistryRecordForApprovalRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> SubmitRegistryRecordForApprovalRequest:
    out: SubmitRegistryRecordForApprovalRequest = {}  # type: ignore[typeddict-item]
    if data.get("registryId") is not None:
        out["registry_id"] = data["registryId"]
    else:
        out["registry_id"] = ""
    if data.get("recordId") is not None:
        out["record_id"] = data["recordId"]
    else:
        out["record_id"] = ""
    return out
