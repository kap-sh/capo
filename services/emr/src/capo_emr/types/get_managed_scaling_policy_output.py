"""Generated from Smithy shape ``com.amazonaws.emr#GetManagedScalingPolicyOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr.types.managed_scaling_policy


class GetManagedScalingPolicyOutput(TypedDict, closed=True):
    managed_scaling_policy: NotRequired[
        "capo_emr.types.managed_scaling_policy.ManagedScalingPolicy"
    ]
    """<p>Specifies the managed scaling policy that is attached to an Amazon EMR cluster. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetManagedScalingPolicyOutput:
    out: GetManagedScalingPolicyOutput = {}  # type: ignore[typeddict-item]
    if data.get("ManagedScalingPolicy") is not None:
        import capo_emr.types.managed_scaling_policy

        out["managed_scaling_policy"] = (
            capo_emr.types.managed_scaling_policy._deserialize_aws_json_1_1(
                data["ManagedScalingPolicy"]
            )
        )
    return out
