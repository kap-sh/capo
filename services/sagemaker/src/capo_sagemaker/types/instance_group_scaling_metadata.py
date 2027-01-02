"""Generated from Smithy shape ``com.amazonaws.sagemaker#InstanceGroupScalingMetadata``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.instance_count
    import capo_sagemaker.types.target_count


class InstanceGroupScalingMetadata(TypedDict, closed=True):
    instance_count: NotRequired["capo_sagemaker.types.instance_count.InstanceCount"]
    """<p>The current number of instances in the group.</p>"""
    target_count: NotRequired["capo_sagemaker.types.target_count.TargetCount"]
    """<p>The desired number of instances for the group after scaling.</p>"""
    min_count: NotRequired["capo_sagemaker.types.instance_count.InstanceCount"]
    """<p>Minimum instance count of the instance group.</p>"""
    failure_message: NotRequired["str"]
    """<p>An error message describing why the scaling operation failed, if applicable.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> InstanceGroupScalingMetadata:
    out: InstanceGroupScalingMetadata = {}  # type: ignore[typeddict-item]
    if data.get("InstanceCount") is not None:
        out["instance_count"] = data["InstanceCount"]
    if data.get("TargetCount") is not None:
        out["target_count"] = data["TargetCount"]
    if data.get("MinCount") is not None:
        out["min_count"] = data["MinCount"]
    if data.get("FailureMessage") is not None:
        out["failure_message"] = data["FailureMessage"]
    return out
