"""Generated from Smithy shape ``com.amazonaws.context#TraverseAgentContextRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_context.errors import DeserializationError

if TYPE_CHECKING:
    import capo_context.types.agent_context_identifier
    import capo_context.types.generic_node_id
    import capo_context.types.traversal_strategy


class TraverseAgentContextRequest(TypedDict, closed=True):
    max_results: NotRequired["int"]
    """<p>Maximum total neighbors to return per page.</p>"""
    next_token: NotRequired["str"]
    """<p>Opaque continuation token from a prior response. Omit on the first page.</p>"""
    agent_context_id: (
        "capo_context.types.agent_context_identifier.AgentContextIdentifier"
    )
    """<p>The agent context to traverse, by ID or full Amazon Resource Name (ARN).</p>"""
    node_id: "capo_context.types.generic_node_id.GenericNodeId"
    """<p>The ID of the seed node to start traversal from.</p>"""
    traversal_strategy: "capo_context.types.traversal_strategy.TraversalStrategy"
    """<p>Traversal directives: which edge types to follow, direction, and max depth.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: TraverseAgentContextRequest) -> dict:
    out: dict = {}
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    out["agentContextId"] = value["agent_context_id"]
    out["nodeId"] = value["node_id"]
    import capo_context.types.traversal_strategy

    out["traversalStrategy"] = capo_context.types.traversal_strategy.serialize_cbor(
        value["traversal_strategy"]
    )
    return out


def deserialize_cbor(data: dict) -> TraverseAgentContextRequest:
    out: TraverseAgentContextRequest = {}  # type: ignore[typeddict-item]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("agentContextId") is not None:
        out["agent_context_id"] = data["agentContextId"]
    else:
        out["agent_context_id"] = ""
    if data.get("nodeId") is not None:
        out["node_id"] = data["nodeId"]
    else:
        out["node_id"] = ""
    if data.get("traversalStrategy") is not None:
        import capo_context.types.traversal_strategy

        out["traversal_strategy"] = (
            capo_context.types.traversal_strategy.deserialize_cbor(
                data["traversalStrategy"]
            )
        )
    else:
        raise DeserializationError(
            "TraverseAgentContextRequest.traversal_strategy required"
        )
    return out
