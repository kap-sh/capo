"""Generated from Smithy shape ``com.amazonaws.emr#StepStateChangeReason``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr.types.step_state_change_reason_code
    import capo_emr.types.string


class StepStateChangeReason(TypedDict, closed=True):
    code: NotRequired[
        "capo_emr.types.step_state_change_reason_code.StepStateChangeReasonCode"
    ]
    """<p>The programmable code for the state change reason. Note: Currently, the service provides no code for the state change.</p>"""
    message: NotRequired["capo_emr.types.string.String"]
    """<p>The descriptive message for the state change reason.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> StepStateChangeReason:
    out: StepStateChangeReason = {}  # type: ignore[typeddict-item]
    if data.get("Code") is not None:
        import capo_emr.types.step_state_change_reason_code

        out["code"] = (
            capo_emr.types.step_state_change_reason_code._deserialize_aws_json_1_1(
                data["Code"]
            )
        )
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    return out
