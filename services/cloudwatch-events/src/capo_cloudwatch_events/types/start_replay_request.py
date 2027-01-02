"""Generated from Smithy shape ``com.amazonaws.cloudwatchevents#StartReplayRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_events.types.arn
    import capo_cloudwatch_events.types.replay_description
    import capo_cloudwatch_events.types.replay_destination
    import capo_cloudwatch_events.types.replay_name
    import capo_cloudwatch_events.types.timestamp


class StartReplayRequest(TypedDict, closed=True):
    replay_name: "capo_cloudwatch_events.types.replay_name.ReplayName"
    """<p>The name of the replay to start.</p>"""
    description: NotRequired[
        "capo_cloudwatch_events.types.replay_description.ReplayDescription"
    ]
    """<p>A description for the replay to start.</p>"""
    event_source_arn: "capo_cloudwatch_events.types.arn.Arn"
    """<p>The ARN of the archive to replay events from.</p>"""
    event_start_time: "capo_cloudwatch_events.types.timestamp.Timestamp"
    """<p>A time stamp for the time to start replaying events. Only events that occurred between the <code>EventStartTime</code> and <code>EventEndTime</code> are replayed.</p>"""
    event_end_time: "capo_cloudwatch_events.types.timestamp.Timestamp"
    """<p>A time stamp for the time to stop replaying events. Only events that occurred between the <code>EventStartTime</code> and <code>EventEndTime</code> are replayed.</p>"""
    destination: "capo_cloudwatch_events.types.replay_destination.ReplayDestination"
    """<p>A <code>ReplayDestination</code> object that includes details about the destination for the replay.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: StartReplayRequest) -> dict:
    out: dict = {}
    out["ReplayName"] = value["replay_name"]
    if "description" in value:
        out["Description"] = value["description"]
    out["EventSourceArn"] = value["event_source_arn"]
    import capo_cloudwatch_events.types.timestamp

    out["EventStartTime"] = (
        capo_cloudwatch_events.types.timestamp._serialize_aws_json_1_1(
            value["event_start_time"]
        )
    )
    import capo_cloudwatch_events.types.timestamp

    out["EventEndTime"] = (
        capo_cloudwatch_events.types.timestamp._serialize_aws_json_1_1(
            value["event_end_time"]
        )
    )
    import capo_cloudwatch_events.types.replay_destination

    out["Destination"] = (
        capo_cloudwatch_events.types.replay_destination._serialize_aws_json_1_1(
            value["destination"]
        )
    )
    return out
