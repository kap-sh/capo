"""Generated from Smithy shape ``com.amazonaws.context#ListTasksRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_context.types.agent_context_identifier
    import capo_context.types.max_results
    import capo_context.types.pagination_token
    import capo_context.types.task_status
    import capo_context.types.task_type


class ListTasksRequest(TypedDict, closed=True):
    agent_context_id: (
        "capo_context.types.agent_context_identifier.AgentContextIdentifier"
    )
    """<p>The agent context, as an ID or ARN.</p>"""
    status: NotRequired["capo_context.types.task_status.TaskStatus"]
    """<p>Specify a status to list only the tasks with that status.</p>"""
    type: NotRequired["capo_context.types.task_type.TaskType"]
    """<p>Specify a type to list only the tasks of that type.</p>"""
    max_results: NotRequired["capo_context.types.max_results.MaxResults"]
    """<p>The maximum number of tasks to return in one page, from 1–100. The service can return fewer. Defaults to 20. A value outside 1–100 fails with <code>ValidationException</code>.</p>"""
    next_token: NotRequired["capo_context.types.pagination_token.PaginationToken"]
    """<p>The pagination token from a previous ListTasks response. Omit it for the first page, and keep the <code>status</code> and <code>type</code> filters the same on every page.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ListTasksRequest) -> dict:
    out: dict = {}
    out["agentContextId"] = value["agent_context_id"]
    if "status" in value:
        import capo_context.types.task_status

        out["status"] = capo_context.types.task_status.serialize_cbor(value["status"])
    if "type" in value:
        import capo_context.types.task_type

        out["type"] = capo_context.types.task_type.serialize_cbor(value["type"])
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


def deserialize_cbor(data: dict) -> ListTasksRequest:
    out: ListTasksRequest = {}  # type: ignore[typeddict-item]
    if data.get("agentContextId") is not None:
        out["agent_context_id"] = data["agentContextId"]
    else:
        out["agent_context_id"] = ""
    if data.get("status") is not None:
        import capo_context.types.task_status

        out["status"] = capo_context.types.task_status.deserialize_cbor(data["status"])
    if data.get("type") is not None:
        import capo_context.types.task_type

        out["type"] = capo_context.types.task_type.deserialize_cbor(data["type"])
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
