"""Generated from Smithy shape ``com.amazonaws.organizations#EffectivePolicy``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_organizations.types.effective_policy_type
    import capo_organizations.types.policy_content
    import capo_organizations.types.policy_target_id
    import capo_organizations.types.timestamp


class EffectivePolicy(TypedDict, closed=True):
    policy_content: NotRequired["capo_organizations.types.policy_content.PolicyContent"]
    """<p>The text content of the policy.</p>"""
    last_updated_timestamp: NotRequired["capo_organizations.types.timestamp.Timestamp"]
    """<p>The time of the last update to this policy.</p>"""
    target_id: NotRequired["capo_organizations.types.policy_target_id.PolicyTargetId"]
    """<p>The account ID of the policy target. </p>"""
    policy_type: NotRequired[
        "capo_organizations.types.effective_policy_type.EffectivePolicyType"
    ]
    """<p>The policy type.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> EffectivePolicy:
    out: EffectivePolicy = {}  # type: ignore[typeddict-item]
    if data.get("PolicyContent") is not None:
        out["policy_content"] = data["PolicyContent"]
    if data.get("LastUpdatedTimestamp") is not None:
        import capo_organizations.types.timestamp

        out["last_updated_timestamp"] = (
            capo_organizations.types.timestamp._deserialize_aws_json_1_1(
                data["LastUpdatedTimestamp"]
            )
        )
    if data.get("TargetId") is not None:
        out["target_id"] = data["TargetId"]
    if data.get("PolicyType") is not None:
        import capo_organizations.types.effective_policy_type

        out["policy_type"] = (
            capo_organizations.types.effective_policy_type._deserialize_aws_json_1_1(
                data["PolicyType"]
            )
        )
    return out
