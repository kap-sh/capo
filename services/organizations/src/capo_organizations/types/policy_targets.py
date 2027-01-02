"""Generated from Smithy shape ``com.amazonaws.organizations#PolicyTargets``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_organizations.types.policy_target_summary

PolicyTargets: TypeAlias = list[
    "capo_organizations.types.policy_target_summary.PolicyTargetSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> PolicyTargets:
    import capo_organizations.types.policy_target_summary

    out: PolicyTargets = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_organizations.types.policy_target_summary._deserialize_aws_json_1_1(
                item
            )
        )
    return out
