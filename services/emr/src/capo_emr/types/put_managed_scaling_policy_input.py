"""Generated from Smithy shape ``com.amazonaws.emr#PutManagedScalingPolicyInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr.types.cluster_id
    import capo_emr.types.managed_scaling_policy


class PutManagedScalingPolicyInput(TypedDict, closed=True):
    cluster_id: NotRequired["capo_emr.types.cluster_id.ClusterId"]
    """<p>Specifies the ID of an Amazon EMR cluster where the managed scaling policy is attached. </p>"""
    managed_scaling_policy: NotRequired[
        "capo_emr.types.managed_scaling_policy.ManagedScalingPolicy"
    ]
    """<p>Specifies the constraints for the managed scaling policy. </p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: PutManagedScalingPolicyInput) -> dict:
    out: dict = {}
    if "cluster_id" in value:
        out["ClusterId"] = value["cluster_id"]
    if "managed_scaling_policy" in value:
        import capo_emr.types.managed_scaling_policy

        out["ManagedScalingPolicy"] = (
            capo_emr.types.managed_scaling_policy._serialize_aws_json_1_1(
                value["managed_scaling_policy"]
            )
        )
    return out
