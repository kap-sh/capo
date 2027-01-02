"""Generated from Smithy shape ``com.amazonaws.cloudwatchevents#Replay``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_events.types.arn
    import capo_cloudwatch_events.types.replay_name
    import capo_cloudwatch_events.types.replay_state
    import capo_cloudwatch_events.types.replay_state_reason
    import capo_cloudwatch_events.types.timestamp


class Replay(TypedDict, closed=True):
    replay_name: NotRequired["capo_cloudwatch_events.types.replay_name.ReplayName"]
    """<p>The name of the replay.</p>"""
    event_source_arn: NotRequired["capo_cloudwatch_events.types.arn.Arn"]
    """<p>The ARN of the archive to replay event from.</p>"""
    state: NotRequired["capo_cloudwatch_events.types.replay_state.ReplayState"]
    """<p>The current state of the replay.</p>"""
    state_reason: NotRequired[
        "capo_cloudwatch_events.types.replay_state_reason.ReplayStateReason"
    ]
    """<p>A description of why the replay is in the current state.</p>"""
    event_start_time: NotRequired["capo_cloudwatch_events.types.timestamp.Timestamp"]
    """<p>A time stamp for the time to start replaying events. This is determined by the time in the event as described in <a href="https://docs.aws.amazon.com/eventbridge/latest/APIReference/API_PutEventsRequestEntry.html#eventbridge-Type-PutEventsRequestEntry-Time">Time</a>.</p>"""
    event_end_time: NotRequired["capo_cloudwatch_events.types.timestamp.Timestamp"]
    """<p>A time stamp for the time to start replaying events. Any event with a creation time prior to the <code>EventEndTime</code> specified is replayed.</p>"""
    event_last_replayed_time: NotRequired[
        "capo_cloudwatch_events.types.timestamp.Timestamp"
    ]
    """<p>A time stamp for the time that the last event was replayed.</p>"""
    replay_start_time: NotRequired["capo_cloudwatch_events.types.timestamp.Timestamp"]
    """<p>A time stamp for the time that the replay started.</p>"""
    replay_end_time: NotRequired["capo_cloudwatch_events.types.timestamp.Timestamp"]
    """<p>A time stamp for the time that the replay completed.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> Replay:
    out: Replay = {}  # type: ignore[typeddict-item]
    if data.get("ReplayName") is not None:
        out["replay_name"] = data["ReplayName"]
    if data.get("EventSourceArn") is not None:
        out["event_source_arn"] = data["EventSourceArn"]
    if data.get("State") is not None:
        import capo_cloudwatch_events.types.replay_state

        out["state"] = (
            capo_cloudwatch_events.types.replay_state._deserialize_aws_json_1_1(
                data["State"]
            )
        )
    if data.get("StateReason") is not None:
        out["state_reason"] = data["StateReason"]
    if data.get("EventStartTime") is not None:
        import capo_cloudwatch_events.types.timestamp

        out["event_start_time"] = (
            capo_cloudwatch_events.types.timestamp._deserialize_aws_json_1_1(
                data["EventStartTime"]
            )
        )
    if data.get("EventEndTime") is not None:
        import capo_cloudwatch_events.types.timestamp

        out["event_end_time"] = (
            capo_cloudwatch_events.types.timestamp._deserialize_aws_json_1_1(
                data["EventEndTime"]
            )
        )
    if data.get("EventLastReplayedTime") is not None:
        import capo_cloudwatch_events.types.timestamp

        out["event_last_replayed_time"] = (
            capo_cloudwatch_events.types.timestamp._deserialize_aws_json_1_1(
                data["EventLastReplayedTime"]
            )
        )
    if data.get("ReplayStartTime") is not None:
        import capo_cloudwatch_events.types.timestamp

        out["replay_start_time"] = (
            capo_cloudwatch_events.types.timestamp._deserialize_aws_json_1_1(
                data["ReplayStartTime"]
            )
        )
    if data.get("ReplayEndTime") is not None:
        import capo_cloudwatch_events.types.timestamp

        out["replay_end_time"] = (
            capo_cloudwatch_events.types.timestamp._deserialize_aws_json_1_1(
                data["ReplayEndTime"]
            )
        )
    return out
