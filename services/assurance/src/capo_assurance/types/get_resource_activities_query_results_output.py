"""Generated from Smithy shape ``com.amazonaws.assurance#GetResourceActivitiesQueryResultsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.pagination_token
    import capo_assurance.types.resource_activities_entry_list
    import capo_assurance.types.resource_activities_query_status


class GetResourceActivitiesQueryResultsOutput(TypedDict, closed=True):
    status: "capo_assurance.types.resource_activities_query_status.ResourceActivitiesQueryStatus"
    """<p>The status of the query. Valid values:</p> <ul> <li> <p> <code>COMPLETE</code> – The query finished, and the results are available.</p> </li> <li> <p> <code>EXPIRED</code> – The query and its results are no longer available. Start a new query.</p> </li> <li> <p> <code>FAILED</code> – The query failed, and no results are available.</p> </li> <li> <p> <code>RUNNING</code> – The query is still running. Call the operation again later.</p> </li> </ul>"""
    entries: NotRequired[
        "capo_assurance.types.resource_activities_entry_list.ResourceActivitiesEntryList"
    ]
    """<p>A page of query results. The response includes this field only when <code>status</code> is <code>COMPLETE</code> and the query found activity.</p>"""
    next_token: NotRequired["capo_assurance.types.pagination_token.PaginationToken"]
    """<p>The pagination token for the next page of results. The response includes this field only when <code>status</code> is <code>COMPLETE</code> and more results are available.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: GetResourceActivitiesQueryResultsOutput) -> dict:
    out: dict = {}
    import capo_assurance.types.resource_activities_query_status

    out["status"] = (
        capo_assurance.types.resource_activities_query_status.serialize_cbor(
            value["status"]
        )
    )
    if "entries" in value:
        import capo_assurance.types.resource_activities_entry_list

        out["entries"] = (
            capo_assurance.types.resource_activities_entry_list.serialize_cbor(
                value["entries"]
            )
        )
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


def deserialize_cbor(data: dict) -> GetResourceActivitiesQueryResultsOutput:
    out: GetResourceActivitiesQueryResultsOutput = {}  # type: ignore[typeddict-item]
    if data.get("status") is not None:
        import capo_assurance.types.resource_activities_query_status

        out["status"] = (
            capo_assurance.types.resource_activities_query_status.deserialize_cbor(
                data["status"]
            )
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_assurance.types.resource_activities_query_status.ResourceActivitiesQueryStatus",
            "",
        )
    if data.get("entries") is not None:
        import capo_assurance.types.resource_activities_entry_list

        out["entries"] = (
            capo_assurance.types.resource_activities_entry_list.deserialize_cbor(
                data["entries"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
