"""Generated from Smithy shape ``com.amazonaws.agentdiscovery#SearchPublicRecordsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_agent_discovery.types.max_results
    import capo_agent_discovery.types.next_token
    import capo_agent_discovery.types.search_filter_expression
    import capo_agent_discovery.types.search_query


class SearchPublicRecordsRequest(TypedDict, closed=True):
    search_query: NotRequired["capo_agent_discovery.types.search_query.searchQuery"]
    """Free-text natural-language query (ARD `text`). Drives semantic + lexical ranking."""
    filters: NotRequired[
        "capo_agent_discovery.types.search_filter_expression.SearchFilterExpression"
    ]
    """Structured filter narrowing the results, in the grammar of Agent Registry's SearchDiscoverableRegistryRecords `filters`: `$eq`, `$ne` and `$in` on a field, with `$and` or `$or` over single-condition objects, never nested. Fields are `identifier`, `domain`, `recordType`, `descriptorType`, `provenance` and `recordVersion`, and `identifier` also takes `$prefix`. For example `{"recordType": {"$eq": "AGENT"}}` or `{"$or": [{"recordType": {"$eq": "MCP"}}, {"domain": {"$eq": "acme.com"}}]}`. <p>Limits, the same ones Agent Registry applies: at most 10 conditions, `$in` takes 1-25 values, values are strings of 1-512 characters, and `{}` is invalid. A `document` can't carry `@length`, so the service enforces these and answers a filter past them with a ValidationException, as Agent Registry does."""
    max_results: NotRequired["capo_agent_discovery.types.max_results.maxResults"]
    """Max records per page. Default 20, max 100."""
    next_token: NotRequired["capo_agent_discovery.types.next_token.nextToken"]
    """Opaque composite-cursor pagination token (O-DM12)."""


# --- restJson1 ser/de ---
def serialize_json(value: SearchPublicRecordsRequest) -> dict:
    out: dict = {}
    if "search_query" in value:
        out["query"] = value["search_query"]
    if "filters" in value:
        out["filters"] = value["filters"]
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


def deserialize_json(data: dict) -> SearchPublicRecordsRequest:
    out: SearchPublicRecordsRequest = {}  # type: ignore[typeddict-item]
    if data.get("query") is not None:
        out["search_query"] = data["query"]
    if data.get("filters") is not None:
        out["filters"] = data["filters"]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
