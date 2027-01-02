"""Generated from Smithy shape ``com.amazonaws.dynamodb#AutoScalingPolicyDescriptionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_dynamodb.types.auto_scaling_policy_description

AutoScalingPolicyDescriptionList: TypeAlias = list[
    "capo_dynamodb.types.auto_scaling_policy_description.AutoScalingPolicyDescription"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> AutoScalingPolicyDescriptionList:
    import capo_dynamodb.types.auto_scaling_policy_description

    out: AutoScalingPolicyDescriptionList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_dynamodb.types.auto_scaling_policy_description._deserialize_aws_json_1_0(
                item
            )
        )
    return out
