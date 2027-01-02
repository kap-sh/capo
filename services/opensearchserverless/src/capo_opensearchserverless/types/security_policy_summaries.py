"""Generated from Smithy shape ``com.amazonaws.opensearchserverless#SecurityPolicySummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_opensearchserverless.types.security_policy_summary

SecurityPolicySummaries: TypeAlias = list[
    "capo_opensearchserverless.types.security_policy_summary.SecurityPolicySummary"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> SecurityPolicySummaries:
    import capo_opensearchserverless.types.security_policy_summary

    out: SecurityPolicySummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_opensearchserverless.types.security_policy_summary._deserialize_aws_json_1_0(
                item
            )
        )
    return out
