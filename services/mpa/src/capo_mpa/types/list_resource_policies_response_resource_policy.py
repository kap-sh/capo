"""Generated from Smithy shape ``com.amazonaws.mpa#ListResourcePoliciesResponseResourcePolicy``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mpa.types.policy_type
    import capo_mpa.types.string


class ListResourcePoliciesResponseResourcePolicy(TypedDict, closed=True):
    policy_arn: NotRequired["capo_mpa.types.string.String"]
    """<p>Amazon Resource Name (ARN) for policy.</p>"""
    policy_type: NotRequired["capo_mpa.types.policy_type.PolicyType"]
    """<p>The type of policy.</p>"""
    policy_name: NotRequired["capo_mpa.types.string.String"]
    """<p>Name of the policy.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListResourcePoliciesResponseResourcePolicy:
    out: ListResourcePoliciesResponseResourcePolicy = {}  # type: ignore[typeddict-item]
    if data.get("PolicyArn") is not None:
        out["policy_arn"] = data["PolicyArn"]
    if data.get("PolicyType") is not None:
        import capo_mpa.types.policy_type

        out["policy_type"] = capo_mpa.types.policy_type._deserialize_json(
            data["PolicyType"]
        )
    if data.get("PolicyName") is not None:
        out["policy_name"] = data["PolicyName"]
    return out
