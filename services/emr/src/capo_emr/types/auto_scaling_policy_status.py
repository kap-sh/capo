"""Generated from Smithy shape ``com.amazonaws.emr#AutoScalingPolicyStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr.types.auto_scaling_policy_state
    import capo_emr.types.auto_scaling_policy_state_change_reason


class AutoScalingPolicyStatus(TypedDict, closed=True):
    state: NotRequired[
        "capo_emr.types.auto_scaling_policy_state.AutoScalingPolicyState"
    ]
    """<p>Indicates the status of the automatic scaling policy.</p>"""
    state_change_reason: NotRequired[
        "capo_emr.types.auto_scaling_policy_state_change_reason.AutoScalingPolicyStateChangeReason"
    ]
    """<p>The reason for a change in status.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AutoScalingPolicyStatus:
    out: AutoScalingPolicyStatus = {}  # type: ignore[typeddict-item]
    if data.get("State") is not None:
        import capo_emr.types.auto_scaling_policy_state

        out["state"] = (
            capo_emr.types.auto_scaling_policy_state._deserialize_aws_json_1_1(
                data["State"]
            )
        )
    if data.get("StateChangeReason") is not None:
        import capo_emr.types.auto_scaling_policy_state_change_reason

        out["state_change_reason"] = (
            capo_emr.types.auto_scaling_policy_state_change_reason._deserialize_aws_json_1_1(
                data["StateChangeReason"]
            )
        )
    return out
