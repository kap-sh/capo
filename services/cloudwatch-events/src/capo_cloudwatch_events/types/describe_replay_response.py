"""Generated from Smithy shape ``com.amazonaws.cloudwatchevents#DescribeReplayResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_events.types.arn
    import capo_cloudwatch_events.types.replay_arn
    import capo_cloudwatch_events.types.replay_description
    import capo_cloudwatch_events.types.replay_destination
    import capo_cloudwatch_events.types.replay_name
    import capo_cloudwatch_events.types.replay_state
    import capo_cloudwatch_events.types.replay_state_reason
    import capo_cloudwatch_events.types.timestamp


class DescribeReplayResponse(TypedDict, closed=True):
    replay_name: NotRequired["capo_cloudwatch_events.types.replay_name.ReplayName"]
    """<p>The name of the replay.</p>"""
    replay_arn: NotRequired["capo_cloudwatch_events.types.replay_arn.ReplayArn"]
    """<p>The ARN of the replay.</p>"""
    description: NotRequired[
        "capo_cloudwatch_events.types.replay_description.ReplayDescription"
    ]
    """<p>The description of the replay.</p>"""
    state: NotRequired["capo_cloudwatch_events.types.replay_state.ReplayState"]
    """<p>The current state of the replay.</p>"""
    state_reason: NotRequired[
        "capo_cloudwatch_events.types.replay_state_reason.ReplayStateReason"
    ]
    """<p>The reason that the replay is in the current state.</p>"""
    event_source_arn: NotRequired["capo_cloudwatch_events.types.arn.Arn"]
    """<p>The ARN of the archive events were replayed from.</p>"""
    destination: NotRequired[
        "capo_cloudwatch_events.types.replay_destination.ReplayDestination"
    ]
    """<p>A <code>ReplayDestination</code> object that contains details about the replay.</p>"""
    event_start_time: NotRequired["capo_cloudwatch_events.types.timestamp.Timestamp"]
    """<p>The time stamp of the first event that was last replayed from the archive.</p>"""
    event_end_time: NotRequired["capo_cloudwatch_events.types.timestamp.Timestamp"]
    """<p>The time stamp for the last event that was replayed from the archive.</p>"""
    event_last_replayed_time: NotRequired[
        "capo_cloudwatch_events.types.timestamp.Timestamp"
    ]
    """<p>The time that the event was last replayed.</p>"""
    replay_start_time: NotRequired["capo_cloudwatch_events.types.timestamp.Timestamp"]
    """<p>A time stamp for the time that the replay started.</p>"""
    replay_end_time: NotRequired["capo_cloudwatch_events.types.timestamp.Timestamp"]
    """<p>A time stamp for the time that the replay stopped.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeReplayResponse:
    out: DescribeReplayResponse = {}  # type: ignore[typeddict-item]
    if data.get("ReplayName") is not None:
        out["replay_name"] = data["ReplayName"]
    if data.get("ReplayArn") is not None:
        out["replay_arn"] = data["ReplayArn"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("State") is not None:
        import capo_cloudwatch_events.types.replay_state

        out["state"] = (
            capo_cloudwatch_events.types.replay_state._deserialize_aws_json_1_1(
                data["State"]
            )
        )
    if data.get("StateReason") is not None:
        out["state_reason"] = data["StateReason"]
    if data.get("EventSourceArn") is not None:
        out["event_source_arn"] = data["EventSourceArn"]
    if data.get("Destination") is not None:
        import capo_cloudwatch_events.types.replay_destination

        out["destination"] = (
            capo_cloudwatch_events.types.replay_destination._deserialize_aws_json_1_1(
                data["Destination"]
            )
        )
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
