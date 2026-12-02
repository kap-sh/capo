"""Generated from Smithy shape ``com.amazonaws.agentregistry#SearchDiscoverableRegistryRecordsResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_agent_registry.types.registry_record_summary_list
    import capo_agent_registry.types.search_type


class SearchDiscoverableRegistryRecordsResponse(TypedDict, closed=True):
    registry_records: "capo_agent_registry.types.registry_record_summary_list.RegistryRecordSummaryList"
    """<p> The registry records that match the search query, ordered by relevance. A page can contain fewer than <code>maxResults</code> records, or none, even when the response includes a <code>nextToken</code>. To retrieve every result, continue until the response has no <code>nextToken</code>.</p>"""
    search_type: NotRequired["capo_agent_registry.types.search_type.SearchType"]
    """<p> Specifies the search type that the service used to rank the returned records. If you omitted <code>searchType</code> in the request, this is the default for the Amazon Web Services Region: <code>HYBRID</code> where semantic search is supported, and <code>KEYWORD</code> elsewhere.</p>"""
    next_token: NotRequired["str"]
    """<p> The pagination token to pass to a subsequent request to retrieve the next page of results. This field is absent when there are no more results, or when the search has returned the maximum number of results for its search type.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: SearchDiscoverableRegistryRecordsResponse) -> dict:
    out: dict = {}
    import capo_agent_registry.types.registry_record_summary_list

    out["registryRecords"] = (
        capo_agent_registry.types.registry_record_summary_list.serialize_json(
            value["registry_records"]
        )
    )
    if "search_type" in value:
        import capo_agent_registry.types.search_type

        out["searchType"] = capo_agent_registry.types.search_type.serialize_json(
            value["search_type"]
        )
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


def deserialize_json(data: dict) -> SearchDiscoverableRegistryRecordsResponse:
    out: SearchDiscoverableRegistryRecordsResponse = {}  # type: ignore[typeddict-item]
    if data.get("registryRecords") is not None:
        import capo_agent_registry.types.registry_record_summary_list

        out["registry_records"] = (
            capo_agent_registry.types.registry_record_summary_list.deserialize_json(
                data["registryRecords"]
            )
        )
    else:
        out["registry_records"] = []
    if data.get("searchType") is not None:
        import capo_agent_registry.types.search_type

        out["search_type"] = capo_agent_registry.types.search_type.deserialize_json(
            data["searchType"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out


def redact_sensitive(
    value: SearchDiscoverableRegistryRecordsResponse,
) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "registry_records" in value:
        import capo_agent_registry.types.registry_record_summary_list

        out["registry_records"] = (
            capo_agent_registry.types.registry_record_summary_list.redact_sensitive(
                value["registry_records"]
            )
        )
    return out
