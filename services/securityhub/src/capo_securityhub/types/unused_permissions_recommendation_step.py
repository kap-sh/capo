"""Generated from Smithy shape ``com.amazonaws.securityhub#UnusedPermissionsRecommendationStep``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string
    import capo_securityhub.types.timestamp


class UnusedPermissionsRecommendationStep(TypedDict, closed=True):
    recommended_action: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p>A recommendation of whether to create or detach a policy for an unused permissions finding.</p>"""
    existing_policy: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p>The contents of the existing policy identified by <code>ExistingPolicyId</code> which needs to be replaced, when the <code>RecommendedAction</code> is <code>CREATE_POLICY</code>.</p>"""
    existing_policy_id: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p>The ID of an existing policy to be replaced or detached.</p>"""
    policy_updated_at: NotRequired["capo_securityhub.types.timestamp.Timestamp"]
    """<p>The time at which the existing policy for the unused permissions finding was last updated.</p>"""
    recommended_policy: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p>The contents of the least-privileged recommended replacement for <code>ExistingPolicyId</code>, when the <code>RecommendedAction</code> is <code>CREATE_POLICY</code>.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UnusedPermissionsRecommendationStep:
    out: UnusedPermissionsRecommendationStep = {}  # type: ignore[typeddict-item]
    if data.get("RecommendedAction") is not None:
        out["recommended_action"] = data["RecommendedAction"]
    if data.get("ExistingPolicy") is not None:
        out["existing_policy"] = data["ExistingPolicy"]
    if data.get("ExistingPolicyId") is not None:
        out["existing_policy_id"] = data["ExistingPolicyId"]
    if data.get("PolicyUpdatedAt") is not None:
        import capo_securityhub.types.timestamp

        out["policy_updated_at"] = capo_securityhub.types.timestamp._deserialize_json(
            data["PolicyUpdatedAt"]
        )
    if data.get("RecommendedPolicy") is not None:
        out["recommended_policy"] = data["RecommendedPolicy"]
    return out
