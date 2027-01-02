"""Generated from Smithy shape ``com.amazonaws.eventbridge#ListApiDestinationsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eventbridge.types.api_destination_name
    import capo_eventbridge.types.connection_arn
    import capo_eventbridge.types.limit_max100
    import capo_eventbridge.types.next_token


class ListApiDestinationsRequest(TypedDict, closed=True):
    name_prefix: NotRequired[
        "capo_eventbridge.types.api_destination_name.ApiDestinationName"
    ]
    """<p>A name prefix to filter results returned. Only API destinations with a name that starts with the prefix are returned.</p>"""
    connection_arn: NotRequired["capo_eventbridge.types.connection_arn.ConnectionArn"]
    """<p>The ARN of the connection specified for the API destination.</p>"""
    next_token: NotRequired["capo_eventbridge.types.next_token.NextToken"]
    """<p>The token returned by a previous call, which you can use to retrieve the next set of results.</p> <p>The value of <code>nextToken</code> is a unique pagination token for each page. To retrieve the next page of results, make the call again using the returned token. Keep all other arguments unchanged.</p> <p> Using an expired pagination token results in an <code>HTTP 400 InvalidToken</code> error.</p>"""
    limit: NotRequired["capo_eventbridge.types.limit_max100.LimitMax100"]
    """<p>The maximum number of API destinations to include in the response.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ListApiDestinationsRequest) -> dict:
    out: dict = {}
    if "name_prefix" in value:
        out["NamePrefix"] = value["name_prefix"]
    if "connection_arn" in value:
        out["ConnectionArn"] = value["connection_arn"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "limit" in value:
        out["Limit"] = value["limit"]
    return out
