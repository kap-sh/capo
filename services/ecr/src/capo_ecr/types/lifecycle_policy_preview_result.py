"""Generated from Smithy shape ``com.amazonaws.ecr#LifecyclePolicyPreviewResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecr.types.image_digest
    import capo_ecr.types.image_tag_list
    import capo_ecr.types.lifecycle_policy_rule_action
    import capo_ecr.types.lifecycle_policy_rule_priority
    import capo_ecr.types.lifecycle_policy_storage_class
    import capo_ecr.types.push_timestamp


class LifecyclePolicyPreviewResult(TypedDict, closed=True):
    image_tags: NotRequired["capo_ecr.types.image_tag_list.ImageTagList"]
    """<p>The list of tags associated with this image.</p>"""
    image_digest: NotRequired["capo_ecr.types.image_digest.ImageDigest"]
    """<p>The <code>sha256</code> digest of the image manifest.</p>"""
    image_pushed_at: NotRequired["capo_ecr.types.push_timestamp.PushTimestamp"]
    """<p>The date and time, expressed in standard JavaScript date format, at which the current image was pushed to the repository.</p>"""
    action: NotRequired[
        "capo_ecr.types.lifecycle_policy_rule_action.LifecyclePolicyRuleAction"
    ]
    """<p>The type of action to be taken.</p>"""
    applied_rule_priority: NotRequired[
        "capo_ecr.types.lifecycle_policy_rule_priority.LifecyclePolicyRulePriority"
    ]
    """<p>The priority of the applied rule.</p>"""
    storage_class: NotRequired[
        "capo_ecr.types.lifecycle_policy_storage_class.LifecyclePolicyStorageClass"
    ]
    """<p>The storage class of the image.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> LifecyclePolicyPreviewResult:
    out: LifecyclePolicyPreviewResult = {}  # type: ignore[typeddict-item]
    if data.get("imageTags") is not None:
        import capo_ecr.types.image_tag_list

        out["image_tags"] = capo_ecr.types.image_tag_list._deserialize_aws_json_1_1(
            data["imageTags"]
        )
    if data.get("imageDigest") is not None:
        out["image_digest"] = data["imageDigest"]
    if data.get("imagePushedAt") is not None:
        import capo_ecr.types.push_timestamp

        out["image_pushed_at"] = (
            capo_ecr.types.push_timestamp._deserialize_aws_json_1_1(
                data["imagePushedAt"]
            )
        )
    if data.get("action") is not None:
        import capo_ecr.types.lifecycle_policy_rule_action

        out["action"] = (
            capo_ecr.types.lifecycle_policy_rule_action._deserialize_aws_json_1_1(
                data["action"]
            )
        )
    if data.get("appliedRulePriority") is not None:
        out["applied_rule_priority"] = data["appliedRulePriority"]
    if data.get("storageClass") is not None:
        import capo_ecr.types.lifecycle_policy_storage_class

        out["storage_class"] = (
            capo_ecr.types.lifecycle_policy_storage_class._deserialize_aws_json_1_1(
                data["storageClass"]
            )
        )
    return out
