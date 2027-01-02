"""Generated from Smithy shape ``com.amazonaws.ecr#LifecyclePolicyRuleAction``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecr.types.image_action_type
    import capo_ecr.types.lifecycle_policy_target_storage_class


class LifecyclePolicyRuleAction(TypedDict, closed=True):
    type: NotRequired["capo_ecr.types.image_action_type.ImageActionType"]
    """<p>The type of action to be taken.</p>"""
    target_storage_class: NotRequired[
        "capo_ecr.types.lifecycle_policy_target_storage_class.LifecyclePolicyTargetStorageClass"
    ]
    """<p>The target storage class for the action. This is only present when the <code>type</code> is <code>TRANSITION.</code> </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> LifecyclePolicyRuleAction:
    out: LifecyclePolicyRuleAction = {}  # type: ignore[typeddict-item]
    if data.get("type") is not None:
        import capo_ecr.types.image_action_type

        out["type"] = capo_ecr.types.image_action_type._deserialize_aws_json_1_1(
            data["type"]
        )
    if data.get("targetStorageClass") is not None:
        import capo_ecr.types.lifecycle_policy_target_storage_class

        out["target_storage_class"] = (
            capo_ecr.types.lifecycle_policy_target_storage_class._deserialize_aws_json_1_1(
                data["targetStorageClass"]
            )
        )
    return out
