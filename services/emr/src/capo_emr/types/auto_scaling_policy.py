"""Generated from Smithy shape ``com.amazonaws.emr#AutoScalingPolicy``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr.types.scaling_constraints
    import capo_emr.types.scaling_rule_list


class AutoScalingPolicy(TypedDict, closed=True):
    constraints: NotRequired["capo_emr.types.scaling_constraints.ScalingConstraints"]
    """<p>The upper and lower Amazon EC2 instance limits for an automatic scaling policy. Automatic scaling activity will not cause an instance group to grow above or below these limits.</p>"""
    rules: NotRequired["capo_emr.types.scaling_rule_list.ScalingRuleList"]
    """<p>The scale-in and scale-out rules that comprise the automatic scaling policy.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AutoScalingPolicy) -> dict:
    out: dict = {}
    if "constraints" in value:
        import capo_emr.types.scaling_constraints

        out["Constraints"] = capo_emr.types.scaling_constraints._serialize_aws_json_1_1(
            value["constraints"]
        )
    if "rules" in value:
        import capo_emr.types.scaling_rule_list

        out["Rules"] = capo_emr.types.scaling_rule_list._serialize_aws_json_1_1(
            value["rules"]
        )
    return out
