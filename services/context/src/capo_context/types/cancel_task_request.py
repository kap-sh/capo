"""Generated from Smithy shape ``com.amazonaws.context#CancelTaskRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_context.types.agent_context_identifier
    import capo_context.types.task_id


class CancelTaskRequest(TypedDict, closed=True):
    agent_context_id: (
        "capo_context.types.agent_context_identifier.AgentContextIdentifier"
    )
    """<p>The agent context, as an ID or ARN.</p>"""
    task_id: "capo_context.types.task_id.TaskId"
    """<p>The ID of the task to cancel.</p>"""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: CancelTaskRequest) -> dict:
    out: dict = {}
    out["agentContextId"] = value["agent_context_id"]
    out["taskId"] = value["task_id"]
    return out
