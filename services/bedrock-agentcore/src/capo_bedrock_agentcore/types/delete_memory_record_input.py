"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#DeleteMemoryRecordInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.memory_id
    import capo_bedrock_agentcore.types.memory_record_id
    import capo_bedrock_agentcore.types.namespace


class DeleteMemoryRecordInput(TypedDict, closed=True):
    memory_id: "capo_bedrock_agentcore.types.memory_id.MemoryId"
    """<p>The identifier of the AgentCore Memory resource from which to delete the memory record.</p>"""
    memory_record_id: "capo_bedrock_agentcore.types.memory_record_id.MemoryRecordId"
    """<p>The identifier of the memory record to delete.</p>"""
    namespace: NotRequired["capo_bedrock_agentcore.types.namespace.Namespace"]
    """<p>The namespace of the memory record to delete. This value is used for IAM condition key authorization.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteMemoryRecordInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteMemoryRecordInput:
    out: DeleteMemoryRecordInput = {}  # type: ignore[typeddict-item]
    if data.get("memoryId") is not None:
        out["memory_id"] = data["memoryId"]
    else:
        out["memory_id"] = ""
    if data.get("memoryRecordId") is not None:
        out["memory_record_id"] = data["memoryRecordId"]
    else:
        out["memory_record_id"] = ""
    if data.get("namespace") is not None:
        out["namespace"] = data["namespace"]
    return out
