"""Generated from Smithy shape ``com.amazonaws.opensearchserverless#AccessPolicySummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_opensearchserverless.types.access_policy_summary

AccessPolicySummaries: TypeAlias = list[
    "capo_opensearchserverless.types.access_policy_summary.AccessPolicySummary"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> AccessPolicySummaries:
    import capo_opensearchserverless.types.access_policy_summary

    out: AccessPolicySummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_opensearchserverless.types.access_policy_summary._deserialize_aws_json_1_0(
                item
            )
        )
    return out
