"""Generated from Smithy shape ``com.amazonaws.dynamodb#AutoScalingSettingsDescription``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dynamodb.types.auto_scaling_policy_description_list
    import capo_dynamodb.types.boolean_object
    import capo_dynamodb.types.positive_long_object
    import capo_dynamodb.types.string


class AutoScalingSettingsDescription(TypedDict, closed=True):
    minimum_units: NotRequired[
        "capo_dynamodb.types.positive_long_object.PositiveLongObject"
    ]
    """<p>The minimum capacity units that a global table or global secondary index should be scaled down to.</p>"""
    maximum_units: NotRequired[
        "capo_dynamodb.types.positive_long_object.PositiveLongObject"
    ]
    """<p>The maximum capacity units that a global table or global secondary index should be scaled up to.</p>"""
    auto_scaling_disabled: NotRequired[
        "capo_dynamodb.types.boolean_object.BooleanObject"
    ]
    """<p>Disabled auto scaling for this global table or global secondary index.</p>"""
    auto_scaling_role_arn: NotRequired["capo_dynamodb.types.string.String"]
    """<p>Role ARN used for configuring the auto scaling policy.</p>"""
    scaling_policies: NotRequired[
        "capo_dynamodb.types.auto_scaling_policy_description_list.AutoScalingPolicyDescriptionList"
    ]
    """<p>Information about the scaling policies.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> AutoScalingSettingsDescription:
    out: AutoScalingSettingsDescription = {}  # type: ignore[typeddict-item]
    if data.get("MinimumUnits") is not None:
        out["minimum_units"] = data["MinimumUnits"]
    if data.get("MaximumUnits") is not None:
        out["maximum_units"] = data["MaximumUnits"]
    if data.get("AutoScalingDisabled") is not None:
        out["auto_scaling_disabled"] = data["AutoScalingDisabled"]
    if data.get("AutoScalingRoleArn") is not None:
        out["auto_scaling_role_arn"] = data["AutoScalingRoleArn"]
    if data.get("ScalingPolicies") is not None:
        import capo_dynamodb.types.auto_scaling_policy_description_list

        out["scaling_policies"] = (
            capo_dynamodb.types.auto_scaling_policy_description_list._deserialize_aws_json_1_0(
                data["ScalingPolicies"]
            )
        )
    return out
