"""Generated from Smithy shape ``com.amazonaws.workmail#ListResourcesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workmail.types.list_resources_filters
    import capo_workmail.types.max_results
    import capo_workmail.types.next_token
    import capo_workmail.types.organization_id


class ListResourcesRequest(TypedDict, closed=True):
    organization_id: "capo_workmail.types.organization_id.OrganizationId"
    """<p>The identifier for the organization under which the resources exist.</p>"""
    next_token: NotRequired["capo_workmail.types.next_token.NextToken"]
    """<p>The token to use to retrieve the next page of results. The first call does not contain any tokens.</p>"""
    max_results: NotRequired["capo_workmail.types.max_results.MaxResults"]
    """<p>The maximum number of results to return in a single call.</p>"""
    filters: NotRequired[
        "capo_workmail.types.list_resources_filters.ListResourcesFilters"
    ]
    """<p>Limit the resource search results based on the filter criteria. You can only use one filter per request.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ListResourcesRequest) -> dict:
    out: dict = {}
    out["OrganizationId"] = value["organization_id"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "filters" in value:
        import capo_workmail.types.list_resources_filters

        out["Filters"] = (
            capo_workmail.types.list_resources_filters._serialize_aws_json_1_1(
                value["filters"]
            )
        )
    return out
