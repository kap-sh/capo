"""Generated from Smithy shape ``com.amazonaws.devopsguru#ListEventsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_devops_guru.types.aws_account_id
    import capo_devops_guru.types.list_events_filters
    import capo_devops_guru.types.list_events_max_results
    import capo_devops_guru.types.uuid_next_token


class ListEventsRequest(TypedDict, closed=True):
    filters: "capo_devops_guru.types.list_events_filters.ListEventsFilters"
    """<p> A <code>ListEventsFilters</code> object used to specify which events to return. </p>"""
    max_results: NotRequired[
        "capo_devops_guru.types.list_events_max_results.ListEventsMaxResults"
    ]
    """<p>The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned <code>nextToken</code> value.</p>"""
    next_token: NotRequired["capo_devops_guru.types.uuid_next_token.UuidNextToken"]
    """<p>The pagination token to use to retrieve the next page of results for this operation. If this value is null, it retrieves the first page.</p>"""
    account_id: NotRequired["capo_devops_guru.types.aws_account_id.AwsAccountId"]
    """<p>The ID of the Amazon Web Services account. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListEventsRequest) -> dict:
    out: dict = {}
    import capo_devops_guru.types.list_events_filters

    out["Filters"] = capo_devops_guru.types.list_events_filters._serialize_json(
        value["filters"]
    )
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "account_id" in value:
        out["AccountId"] = value["account_id"]
    return out
