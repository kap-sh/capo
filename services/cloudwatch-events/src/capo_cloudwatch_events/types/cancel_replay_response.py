"""Generated from Smithy shape ``com.amazonaws.cloudwatchevents#CancelReplayResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_events.types.replay_arn
    import capo_cloudwatch_events.types.replay_state
    import capo_cloudwatch_events.types.replay_state_reason


class CancelReplayResponse(TypedDict, closed=True):
    replay_arn: NotRequired["capo_cloudwatch_events.types.replay_arn.ReplayArn"]
    """<p>The ARN of the replay to cancel.</p>"""
    state: NotRequired["capo_cloudwatch_events.types.replay_state.ReplayState"]
    """<p>The current state of the replay.</p>"""
    state_reason: NotRequired[
        "capo_cloudwatch_events.types.replay_state_reason.ReplayStateReason"
    ]
    """<p>The reason that the replay is in the current state.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CancelReplayResponse:
    out: CancelReplayResponse = {}  # type: ignore[typeddict-item]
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
    return out
