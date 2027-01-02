"""Generated from Smithy shape ``com.amazonaws.organizations#PolicyTypes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_organizations.types.policy_type_summary

PolicyTypes: TypeAlias = list[
    "capo_organizations.types.policy_type_summary.PolicyTypeSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> PolicyTypes:
    import capo_organizations.types.policy_type_summary

    out: PolicyTypes = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_organizations.types.policy_type_summary._deserialize_aws_json_1_1(item)
        )
    return out
