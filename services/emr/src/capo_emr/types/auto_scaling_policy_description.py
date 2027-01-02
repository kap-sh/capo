"""Generated from Smithy shape ``com.amazonaws.emr#AutoScalingPolicyDescription``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr.types.auto_scaling_policy_status
    import capo_emr.types.scaling_constraints
    import capo_emr.types.scaling_rule_list


class AutoScalingPolicyDescription(TypedDict, closed=True):
    status: NotRequired[
        "capo_emr.types.auto_scaling_policy_status.AutoScalingPolicyStatus"
    ]
    """<p>The status of an automatic scaling policy. </p>"""
    constraints: NotRequired["capo_emr.types.scaling_constraints.ScalingConstraints"]
    """<p>The upper and lower Amazon EC2 instance limits for an automatic scaling policy. Automatic scaling activity will not cause an instance group to grow above or below these limits.</p>"""
    rules: NotRequired["capo_emr.types.scaling_rule_list.ScalingRuleList"]
    """<p>The scale-in and scale-out rules that comprise the automatic scaling policy.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AutoScalingPolicyDescription:
    out: AutoScalingPolicyDescription = {}  # type: ignore[typeddict-item]
    if data.get("Status") is not None:
        import capo_emr.types.auto_scaling_policy_status

        out["status"] = (
            capo_emr.types.auto_scaling_policy_status._deserialize_aws_json_1_1(
                data["Status"]
            )
        )
    if data.get("Constraints") is not None:
        import capo_emr.types.scaling_constraints

        out["constraints"] = (
            capo_emr.types.scaling_constraints._deserialize_aws_json_1_1(
                data["Constraints"]
            )
        )
    if data.get("Rules") is not None:
        import capo_emr.types.scaling_rule_list

        out["rules"] = capo_emr.types.scaling_rule_list._deserialize_aws_json_1_1(
            data["Rules"]
        )
    return out
