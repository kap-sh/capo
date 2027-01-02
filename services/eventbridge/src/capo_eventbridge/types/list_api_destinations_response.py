"""Generated from Smithy shape ``com.amazonaws.eventbridge#ListApiDestinationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eventbridge.types.api_destination_response_list
    import capo_eventbridge.types.next_token


class ListApiDestinationsResponse(TypedDict, closed=True):
    api_destinations: NotRequired[
        "capo_eventbridge.types.api_destination_response_list.ApiDestinationResponseList"
    ]
    """<p>An array that includes information about each API destination.</p>"""
    next_token: NotRequired["capo_eventbridge.types.next_token.NextToken"]
    """<p>A token indicating there are more results available. If there are no more results, no token is included in the response.</p> <p>The value of <code>nextToken</code> is a unique pagination token for each page. To retrieve the next page of results, make the call again using the returned token. Keep all other arguments unchanged.</p> <p> Using an expired pagination token results in an <code>HTTP 400 InvalidToken</code> error.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListApiDestinationsResponse:
    out: ListApiDestinationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("ApiDestinations") is not None:
        import capo_eventbridge.types.api_destination_response_list

        out["api_destinations"] = (
            capo_eventbridge.types.api_destination_response_list._deserialize_aws_json_1_1(
                data["ApiDestinations"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
