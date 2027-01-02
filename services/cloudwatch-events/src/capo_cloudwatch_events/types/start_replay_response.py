"""Generated from Smithy shape ``com.amazonaws.cloudwatchevents#StartReplayResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_events.types.replay_arn
    import capo_cloudwatch_events.types.replay_state
    import capo_cloudwatch_events.types.replay_state_reason
    import capo_cloudwatch_events.types.timestamp


class StartReplayResponse(TypedDict, closed=True):
    replay_arn: NotRequired["capo_cloudwatch_events.types.replay_arn.ReplayArn"]
    """<p>The ARN of the replay.</p>"""
    state: NotRequired["capo_cloudwatch_events.types.replay_state.ReplayState"]
    """<p>The state of the replay.</p>"""
    state_reason: NotRequired[
        "capo_cloudwatch_events.types.replay_state_reason.ReplayStateReason"
    ]
    """<p>The reason that the replay is in the state.</p>"""
    replay_start_time: NotRequired["capo_cloudwatch_events.types.timestamp.Timestamp"]
    """<p>The time at which the replay started.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> StartReplayResponse:
    out: StartReplayResponse = {}  # type: ignore[typeddict-item]
    if data.get("ReplayArn") is not None:
        out["replay_arn"] = data["ReplayArn"]
    if data.get("State") is not None:
        import capo_cloudwatch_events.types.replay_state

        out["state"] = (
            capo_cloudwatch_events.types.replay_state._deserialize_aws_json_1_1(
                data["State"]
            )
        )
    if data.get("StateReason") is not None:
        out["state_reason"] = data["StateReason"]
    if data.get("ReplayStartTime") is not None:
        import capo_cloudwatch_events.types.timestamp

        out["replay_start_time"] = (
            capo_cloudwatch_events.types.timestamp._deserialize_aws_json_1_1(
                data["ReplayStartTime"]
            )
        )
    return out
