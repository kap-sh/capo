"""Generated from Smithy shape ``com.amazonaws.swf#LambdaFunctionTimedOutEventAttributes``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_swf.types.event_id
    import capo_swf.types.lambda_function_timeout_type


class LambdaFunctionTimedOutEventAttributes(TypedDict, closed=True):
    scheduled_event_id: "capo_swf.types.event_id.EventId"
    """<p>The ID of the <code>LambdaFunctionScheduled</code> event that was recorded when this activity task was scheduled. To help diagnose issues, use this information to trace back the chain of events leading up to this event.</p>"""
    started_event_id: "capo_swf.types.event_id.EventId"
    """<p>The ID of the <code>ActivityTaskStarted</code> event that was recorded when this activity task started. To help diagnose issues, use this information to trace back the chain of events leading up to this event.</p>"""
    timeout_type: NotRequired[
        "capo_swf.types.lambda_function_timeout_type.LambdaFunctionTimeoutType"
    ]
    """<p>The type of the timeout that caused this event.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> LambdaFunctionTimedOutEventAttributes:
    out: LambdaFunctionTimedOutEventAttributes = {}  # type: ignore[typeddict-item]
    if data.get("scheduledEventId") is not None:
        out["scheduled_event_id"] = data["scheduledEventId"]
    else:
        out["scheduled_event_id"] = 0
    if data.get("startedEventId") is not None:
        out["started_event_id"] = data["startedEventId"]
    else:
        out["started_event_id"] = 0
    if data.get("timeoutType") is not None:
        import capo_swf.types.lambda_function_timeout_type

        out["timeout_type"] = (
            capo_swf.types.lambda_function_timeout_type._deserialize_aws_json_1_0(
                data["timeoutType"]
            )
        )
    return out
