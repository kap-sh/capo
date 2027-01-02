"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#GetLogEventsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.next_token
    import capo_cloudwatch_logs.types.output_log_events


class GetLogEventsResponse(TypedDict, closed=True):
    events: NotRequired["capo_cloudwatch_logs.types.output_log_events.OutputLogEvents"]
    """<p>The events.</p>"""
    next_forward_token: NotRequired["capo_cloudwatch_logs.types.next_token.NextToken"]
    """<p>The token for the next set of items in the forward direction. The token expires after 24 hours. If you have reached the end of the stream, it returns the same token you passed in.</p>"""
    next_backward_token: NotRequired["capo_cloudwatch_logs.types.next_token.NextToken"]
    """<p>The token for the next set of items in the backward direction. The token expires after 24 hours. This token is not null. If you have reached the end of the stream, it returns the same token you passed in.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetLogEventsResponse:
    out: GetLogEventsResponse = {}  # type: ignore[typeddict-item]
    if data.get("events") is not None:
        import capo_cloudwatch_logs.types.output_log_events

        out["events"] = (
            capo_cloudwatch_logs.types.output_log_events._deserialize_aws_json_1_1(
                data["events"]
            )
        )
    if data.get("nextForwardToken") is not None:
        out["next_forward_token"] = data["nextForwardToken"]
    if data.get("nextBackwardToken") is not None:
        out["next_backward_token"] = data["nextBackwardToken"]
    return out
