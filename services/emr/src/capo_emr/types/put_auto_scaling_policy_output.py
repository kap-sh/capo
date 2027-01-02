"""Generated from Smithy shape ``com.amazonaws.emr#PutAutoScalingPolicyOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr.types.arn_type
    import capo_emr.types.auto_scaling_policy_description
    import capo_emr.types.cluster_id
    import capo_emr.types.instance_group_id


class PutAutoScalingPolicyOutput(TypedDict, closed=True):
    cluster_id: NotRequired["capo_emr.types.cluster_id.ClusterId"]
    """<p>Specifies the ID of a cluster. The instance group to which the automatic scaling policy is applied is within this cluster.</p>"""
    instance_group_id: NotRequired["capo_emr.types.instance_group_id.InstanceGroupId"]
    """<p>Specifies the ID of the instance group to which the scaling policy is applied.</p>"""
    auto_scaling_policy: NotRequired[
        "capo_emr.types.auto_scaling_policy_description.AutoScalingPolicyDescription"
    ]
    """<p>The automatic scaling policy definition.</p>"""
    cluster_arn: NotRequired["capo_emr.types.arn_type.ArnType"]
    """<p>The Amazon Resource Name (ARN) of the cluster.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> PutAutoScalingPolicyOutput:
    out: PutAutoScalingPolicyOutput = {}  # type: ignore[typeddict-item]
    if data.get("ClusterId") is not None:
        out["cluster_id"] = data["ClusterId"]
    if data.get("InstanceGroupId") is not None:
        out["instance_group_id"] = data["InstanceGroupId"]
    if data.get("AutoScalingPolicy") is not None:
        import capo_emr.types.auto_scaling_policy_description

        out["auto_scaling_policy"] = (
            capo_emr.types.auto_scaling_policy_description._deserialize_aws_json_1_1(
                data["AutoScalingPolicy"]
            )
        )
    if data.get("ClusterArn") is not None:
        out["cluster_arn"] = data["ClusterArn"]
    return out
