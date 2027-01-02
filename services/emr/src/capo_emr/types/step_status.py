"""Generated from Smithy shape ``com.amazonaws.emr#StepStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr.types.failure_details
    import capo_emr.types.step_state
    import capo_emr.types.step_state_change_reason
    import capo_emr.types.step_timeline


class StepStatus(TypedDict, closed=True):
    state: NotRequired["capo_emr.types.step_state.StepState"]
    """<p>The execution state of the cluster step.</p>"""
    state_change_reason: NotRequired[
        "capo_emr.types.step_state_change_reason.StepStateChangeReason"
    ]
    """<p>The reason for the step execution status change.</p>"""
    failure_details: NotRequired["capo_emr.types.failure_details.FailureDetails"]
    """<p>The details for the step failure including reason, message, and log file path where the root cause was identified.</p>"""
    timeline: NotRequired["capo_emr.types.step_timeline.StepTimeline"]
    """<p>The timeline of the cluster step status over time.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> StepStatus:
    out: StepStatus = {}  # type: ignore[typeddict-item]
    if data.get("State") is not None:
        import capo_emr.types.step_state

        out["state"] = capo_emr.types.step_state._deserialize_aws_json_1_1(
            data["State"]
        )
    if data.get("StateChangeReason") is not None:
        import capo_emr.types.step_state_change_reason

        out["state_change_reason"] = (
            capo_emr.types.step_state_change_reason._deserialize_aws_json_1_1(
                data["StateChangeReason"]
            )
        )
    if data.get("FailureDetails") is not None:
        import capo_emr.types.failure_details

        out["failure_details"] = (
            capo_emr.types.failure_details._deserialize_aws_json_1_1(
                data["FailureDetails"]
            )
        )
    if data.get("Timeline") is not None:
        import capo_emr.types.step_timeline

        out["timeline"] = capo_emr.types.step_timeline._deserialize_aws_json_1_1(
            data["Timeline"]
        )
    return out
