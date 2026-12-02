"""Generated from Smithy shape ``com.amazonaws.agentregistry#SearchDiscoverableRegistryRecordsRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_agent_registry.types.metadata_filter_expression
    import capo_agent_registry.types.registry_id_list
    import capo_agent_registry.types.search_query
    import capo_agent_registry.types.search_type


class SearchDiscoverableRegistryRecordsRequest(TypedDict, closed=True):
    search_query: "capo_agent_registry.types.search_query.SearchQuery"
    """<p> The natural language query to search for matching registry records. If you specify an empty string, the operation returns the records that match the <code>filters</code>, most recently updated first, up to the result limit for the <code>searchType</code>.</p>"""
    registry_ids: "capo_agent_registry.types.registry_id_list.RegistryIdList"
    """<p> The registry identifiers to search within. Currently, you must specify exactly one registry identifier. You can provide either the full Amazon Web Services Resource Name (ARN) or the registry ID.</p>"""
    max_results: NotRequired["int"]
    """<p> The maximum number of results to return in one page. Valid values are 1 through 50 when <code>searchType</code> is <code>KEYWORD</code>, and 1 through 20 when it is <code>HYBRID</code> or <code>SEMANTIC</code>. The default value is 10.</p>"""
    filters: NotRequired[
        "capo_agent_registry.types.metadata_filter_expression.MetadataFilterExpression"
    ]
    """<p> An optional structured JSON metadata filter that narrows the search results. Supports the field-level operators <code>$eq</code>, <code>$ne</code>, and <code>$in</code>, and the logical operators <code>$and</code> and <code>$or</code> on filterable fields.</p> <p> Specifies additional filtering on custom metadata fields using the <code>customMetadata.{key}</code> prefix. For example, to filter by a custom metadata field: <code>{"customMetadata.environment": {"$eq": "production"}}</code>. For a Boolean field, you can also use a native JSON boolean value, for example: <code>{"customMetadata.requiresApproval": {"$eq": true}}</code>.</p>"""
    search_type: NotRequired["capo_agent_registry.types.search_type.SearchType"]
    """<p> Specifies how the service ranks registry records against the search query. If you omit this parameter, the service uses <code>HYBRID</code> in Amazon Web Services Regions that support semantic search and <code>KEYWORD</code> in Regions that do not. The response reports the search type that the service used. Valid values are the following:</p> <ul> <li> <p> <code>KEYWORD</code> – Ranks records by keyword match between the query terms and the record name, description, descriptors, and custom metadata text values. Available in every Amazon Web Services Region.</p> </li> <li> <p> <code>SEMANTIC</code> – Ranks records by semantic similarity to the query and returns the most similar records, up to <code>maxResults</code>, even when none of them closely matches the query.</p> </li> <li> <p> <code>HYBRID</code> – Combines keyword ranking and semantic ranking.</p> </li> </ul> <p> <code>HYBRID</code> and <code>SEMANTIC</code> are available in a limited number of Regions. If you specify either one in a Region that does not support semantic search, the request fails with a <code>ValidationException</code> that has the reason <code>UnsupportedInRegion</code>.</p>"""
    next_token: NotRequired["str"]
    """<p> The pagination token from a previous response. Use it to retrieve the next page of results, and send the same <code>searchQuery</code>, <code>registryIds</code>, <code>filters</code>, and <code>searchType</code> that you used for the first page. If any of them differ, the request fails with a <code>ValidationException</code>. A pagination token expires 15 minutes after the service returns the first page.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: SearchDiscoverableRegistryRecordsRequest) -> dict:
    out: dict = {}
    out["searchQuery"] = value["search_query"]
    import capo_agent_registry.types.registry_id_list

    out["registryIds"] = capo_agent_registry.types.registry_id_list.serialize_json(
        value["registry_ids"]
    )
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    if "filters" in value:
        out["filters"] = value["filters"]
    if "search_type" in value:
        import capo_agent_registry.types.search_type

        out["searchType"] = capo_agent_registry.types.search_type.serialize_json(
            value["search_type"]
        )
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


def deserialize_json(data: dict) -> SearchDiscoverableRegistryRecordsRequest:
    out: SearchDiscoverableRegistryRecordsRequest = {}  # type: ignore[typeddict-item]
    if data.get("searchQuery") is not None:
        out["search_query"] = data["searchQuery"]
    else:
        out["search_query"] = ""
    if data.get("registryIds") is not None:
        import capo_agent_registry.types.registry_id_list

        out["registry_ids"] = (
            capo_agent_registry.types.registry_id_list.deserialize_json(
                data["registryIds"]
            )
        )
    else:
        out["registry_ids"] = []
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("filters") is not None:
        out["filters"] = data["filters"]
    if data.get("searchType") is not None:
        import capo_agent_registry.types.search_type

        out["search_type"] = capo_agent_registry.types.search_type.deserialize_json(
            data["searchType"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out


def redact_sensitive(value: SearchDiscoverableRegistryRecordsRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "search_query" in value:
        out["search_query"] = "*** Sensitive Data Redacted ***"
    if "filters" in value:
        out["filters"] = "*** Sensitive Data Redacted ***"
    return out
