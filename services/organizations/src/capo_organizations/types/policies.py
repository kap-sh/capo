"""Generated from Smithy shape ``com.amazonaws.organizations#Policies``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_organizations.types.policy_summary

Policies: TypeAlias = list["capo_organizations.types.policy_summary.PolicySummary"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> Policies:
    import capo_organizations.types.policy_summary

    out: Policies = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_organizations.types.policy_summary._deserialize_aws_json_1_1(item)
        )
    return out
