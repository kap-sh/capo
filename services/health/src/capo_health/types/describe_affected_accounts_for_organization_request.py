"""Generated from Smithy shape ``com.amazonaws.health#DescribeAffectedAccountsForOrganizationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_health.types.affected_account_filter
    import capo_health.types.event_arn
    import capo_health.types.max_results
    import capo_health.types.next_token


class DescribeAffectedAccountsForOrganizationRequest(TypedDict, closed=True):
    event_arn: "capo_health.types.event_arn.eventArn"
    """<p>The unique identifier for the event. The event ARN has the <code>arn:aws:health:<i>event-region</i>::event/<i>SERVICE</i>/<i>EVENT_TYPE_CODE</i>/<i>EVENT_TYPE_PLUS_ID</i> </code> format.</p> <p>For example, an event ARN might look like the following:</p> <p> <code>arn:aws:health:us-east-1::event/EC2/EC2_INSTANCE_RETIREMENT_SCHEDULED/EC2_INSTANCE_RETIREMENT_SCHEDULED_ABC123-DEF456</code> </p>"""
    next_token: NotRequired["capo_health.types.next_token.nextToken"]
    """<p>If the results of a search are large, only a portion of the results are returned, and a <code>nextToken</code> pagination token is returned in the response. To retrieve the next batch of results, reissue the search request and include the returned token. When all results have been returned, the response does not contain a pagination token value.</p>"""
    max_results: NotRequired["capo_health.types.max_results.maxResults"]
    """<p>The maximum number of items to return in one batch, between 10 and 100, inclusive.</p>"""
    filter: NotRequired[
        "capo_health.types.affected_account_filter.AffectedAccountFilter"
    ]
    """<p>Values to narrow the results returned.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(
    value: DescribeAffectedAccountsForOrganizationRequest,
) -> dict:
    out: dict = {}
    out["eventArn"] = value["event_arn"]
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    if "filter" in value:
        import capo_health.types.affected_account_filter

        out["filter"] = (
            capo_health.types.affected_account_filter._serialize_aws_json_1_1(
                value["filter"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DescribeAffectedAccountsForOrganizationRequest) -> dict:
    out: dict = {}
    out["eventArn"] = value["event_arn"]
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    if "filter" in value:
        import capo_health.types.affected_account_filter

        out["filter"] = capo_health.types.affected_account_filter._serialize_cbor(
            value["filter"]
        )
    return out
