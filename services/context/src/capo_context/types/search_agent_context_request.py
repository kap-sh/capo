"""Generated from Smithy shape ``com.amazonaws.context#SearchAgentContextRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_context.types.agent_context_identifier
    import capo_context.types.search_agent_context_type
    import capo_context.types.search_filter
    import capo_context.types.search_query


class SearchAgentContextRequest(TypedDict, closed=True):
    max_results: NotRequired["int"]
    """<p>Maximum number of results to return per page.</p>"""
    next_token: NotRequired["str"]
    """<p>Opaque continuation token from a prior response. Omit on the first page.</p>"""
    agent_context_id: (
        "capo_context.types.agent_context_identifier.AgentContextIdentifier"
    )
    """<p>The agent context to search, by ID or full Amazon Resource Name (ARN).</p>"""
    query: "capo_context.types.search_query.SearchQuery"
    """<p>The natural-language query or keywords to search for in the agent context. AWS Context interprets it based on <code>searchType</code>: as literal text for <code>KEYWORD</code>, as a semantic concept for <code>SEMANTIC</code>, or as both for <code>AUTO</code>.</p>"""
    filter: NotRequired["capo_context.types.search_filter.SearchFilter"]
    """<p>Optional filter on node attributes: a single comparison, or <code>andAll</code> of comparisons that must all match.</p>"""
    search_type: "capo_context.types.search_agent_context_type.SearchAgentContextType"
    """<p>The search strategy to use. Valid values:</p> <ul> <li> <p> <code>KEYWORD</code> - Full-text keyword matching (BM25).</p> </li> <li> <p> <code>SEMANTIC</code> - Vector similarity of embeddings.</p> </li> <li> <p> <code>AUTO</code> - Keyword matches first, then semantic matches for the remaining results.</p> </li> </ul>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: SearchAgentContextRequest) -> dict:
    out: dict = {}
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    out["agentContextId"] = value["agent_context_id"]
    out["query"] = value["query"]
    if "filter" in value:
        import capo_context.types.search_filter

        out["filter"] = capo_context.types.search_filter.serialize_cbor(value["filter"])
    import capo_context.types.search_agent_context_type

    out["searchType"] = capo_context.types.search_agent_context_type.serialize_cbor(
        value["search_type"]
    )
    return out


def deserialize_cbor(data: dict) -> SearchAgentContextRequest:
    out: SearchAgentContextRequest = {}  # type: ignore[typeddict-item]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("agentContextId") is not None:
        out["agent_context_id"] = data["agentContextId"]
    else:
        out["agent_context_id"] = ""
    if data.get("query") is not None:
        out["query"] = data["query"]
    else:
        out["query"] = ""
    if data.get("filter") is not None:
        import capo_context.types.search_filter

        out["filter"] = capo_context.types.search_filter.deserialize_cbor(
            data["filter"]
        )
    if data.get("searchType") is not None:
        import capo_context.types.search_agent_context_type

        out["search_type"] = (
            capo_context.types.search_agent_context_type.deserialize_cbor(
                data["searchType"]
            )
        )
    else:
        import typing

        out["search_type"] = typing.cast(
            "capo_context.types.search_agent_context_type.SearchAgentContextType", ""
        )
    return out


def redact_sensitive(value: SearchAgentContextRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "query" in value:
        out["query"] = "*** Sensitive Data Redacted ***"
    if "filter" in value:
        out["filter"] = "*** Sensitive Data Redacted ***"
    return out
