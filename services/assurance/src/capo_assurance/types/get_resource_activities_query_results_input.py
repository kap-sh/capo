"""Generated from Smithy shape ``com.amazonaws.assurance#GetResourceActivitiesQueryResultsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.environment_arn
    import capo_assurance.types.max_results
    import capo_assurance.types.pagination_token
    import capo_assurance.types.project_name
    import capo_assurance.types.resource_activities_query_id


class GetResourceActivitiesQueryResultsInput(TypedDict, closed=True):
    environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn"
    """<p>The ARN of the environment that the query ran in.</p>"""
    project: "capo_assurance.types.project_name.ProjectName"
    """<p>The project that the query ran in.</p>"""
    query_id: (
        "capo_assurance.types.resource_activities_query_id.ResourceActivitiesQueryId"
    )
    """<p>The ID of the query, as returned by <code>StartResourceActivitiesQuery</code>.</p>"""
    next_token: NotRequired["capo_assurance.types.pagination_token.PaginationToken"]
    """<p>The pagination token returned by a previous request for the same <code>queryId</code>. Use it to retrieve the next page of results.</p>"""
    max_results: NotRequired["capo_assurance.types.max_results.MaxResults"]
    """<p>The maximum number of results to return on one page. The default is 50. If more results are available, use the <code>nextToken</code> value from the response to get the next page.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: GetResourceActivitiesQueryResultsInput) -> dict:
    out: dict = {}
    out["environmentArn"] = value["environment_arn"]
    out["project"] = value["project"]
    out["queryId"] = value["query_id"]
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    return out


def deserialize_cbor(data: dict) -> GetResourceActivitiesQueryResultsInput:
    out: GetResourceActivitiesQueryResultsInput = {}  # type: ignore[typeddict-item]
    if data.get("environmentArn") is not None:
        out["environment_arn"] = data["environmentArn"]
    else:
        out["environment_arn"] = ""
    if data.get("project") is not None:
        out["project"] = data["project"]
    else:
        out["project"] = ""
    if data.get("queryId") is not None:
        out["query_id"] = data["queryId"]
    else:
        out["query_id"] = ""
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    return out
