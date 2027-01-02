"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#MemorySummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_bedrock_agentcore_control.types.arn
    import capo_bedrock_agentcore_control.types.memory_arn
    import capo_bedrock_agentcore_control.types.memory_id
    import capo_bedrock_agentcore_control.types.memory_status


class MemorySummary(TypedDict, closed=True):
    arn: NotRequired["capo_bedrock_agentcore_control.types.memory_arn.MemoryArn"]
    """<p>The Amazon Resource Name (ARN) of the memory.</p>"""
    id: NotRequired["capo_bedrock_agentcore_control.types.memory_id.MemoryId"]
    """<p>The unique identifier of the memory.</p>"""
    status: NotRequired[
        "capo_bedrock_agentcore_control.types.memory_status.MemoryStatus"
    ]
    """<p>The current status of the memory.</p>"""
    created_at: "datetime.datetime"
    """<p>The timestamp when the memory was created.</p>"""
    updated_at: "datetime.datetime"
    """<p>The timestamp when the memory was last updated.</p>"""
    managed_by_resource_arn: NotRequired["capo_bedrock_agentcore_control.types.arn.Arn"]
    """<p>ARN of the resource managing this memory (e.g. a harness). Null if not managed.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> MemorySummary:
    out: MemorySummary = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("status") is not None:
        import capo_bedrock_agentcore_control.types.memory_status

        out["status"] = (
            capo_bedrock_agentcore_control.types.memory_status._deserialize_json(
                data["status"]
            )
        )
    if data.get("createdAt") is not None:
        import capo_bedrock_agentcore_control.types._prelude.timestamp

        out["created_at"] = (
            capo_bedrock_agentcore_control.types._prelude.timestamp._deserialize_json(
                data["createdAt"]
            )
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("updatedAt") is not None:
        import capo_bedrock_agentcore_control.types._prelude.timestamp

        out["updated_at"] = (
            capo_bedrock_agentcore_control.types._prelude.timestamp._deserialize_json(
                data["updatedAt"]
            )
        )
    else:
        import datetime

        out["updated_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("managedByResourceArn") is not None:
        out["managed_by_resource_arn"] = data["managedByResourceArn"]
    return out
