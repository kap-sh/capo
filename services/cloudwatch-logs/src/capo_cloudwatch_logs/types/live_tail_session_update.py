"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#LiveTailSessionUpdate``."""

import json
from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudwatch_logs._protocol.eventstream import Message

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.live_tail_session_metadata
    import capo_cloudwatch_logs.types.live_tail_session_results


class LiveTailSessionUpdate(TypedDict, closed=True):
    session_metadata: NotRequired[
        "capo_cloudwatch_logs.types.live_tail_session_metadata.LiveTailSessionMetadata"
    ]
    """<p>This object contains the session metadata for a Live Tail session.</p>"""
    session_results: NotRequired[
        "capo_cloudwatch_logs.types.live_tail_session_results.LiveTailSessionResults"
    ]
    """<p>An array, where each member of the array includes the information for one log event in the Live Tail session.</p> <p>A <code>sessionResults</code> array can include as many as 500 log events. If the number of log events matching the request exceeds 500 per second, the log events are sampled down to 500 log events to be included in each <code>sessionUpdate</code> structure.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> LiveTailSessionUpdate:
    out: LiveTailSessionUpdate = {}  # type: ignore[typeddict-item]
    if data.get("sessionMetadata") is not None:
        import capo_cloudwatch_logs.types.live_tail_session_metadata

        out["session_metadata"] = (
            capo_cloudwatch_logs.types.live_tail_session_metadata._deserialize_aws_json_1_1(
                data["sessionMetadata"]
            )
        )
    if data.get("sessionResults") is not None:
        import capo_cloudwatch_logs.types.live_tail_session_results

        out["session_results"] = (
            capo_cloudwatch_logs.types.live_tail_session_results._deserialize_aws_json_1_1(
                data["sessionResults"]
            )
        )
    return out


def _deserialize_event_aws_json_1_1(message: Message) -> LiveTailSessionUpdate:
    headers = message.headers  # noqa: F841
    payload = message.payload  # noqa: F841
    out: LiveTailSessionUpdate = {}  # type: ignore[typeddict-item]
    if payload:
        out = _deserialize_aws_json_1_1(json.loads(payload))
    return out
