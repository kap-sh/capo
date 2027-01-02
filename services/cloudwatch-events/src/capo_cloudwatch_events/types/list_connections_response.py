"""Generated from Smithy shape ``com.amazonaws.cloudwatchevents#ListConnectionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_events.types.connection_response_list
    import capo_cloudwatch_events.types.next_token


class ListConnectionsResponse(TypedDict, closed=True):
    connections: NotRequired[
        "capo_cloudwatch_events.types.connection_response_list.ConnectionResponseList"
    ]
    """<p>An array of connections objects that include details about the connections.</p>"""
    next_token: NotRequired["capo_cloudwatch_events.types.next_token.NextToken"]
    """<p>A token you can use in a subsequent request to retrieve the next set of results.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListConnectionsResponse:
    out: ListConnectionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Connections") is not None:
        import capo_cloudwatch_events.types.connection_response_list

        out["connections"] = (
            capo_cloudwatch_events.types.connection_response_list._deserialize_aws_json_1_1(
                data["Connections"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
