"""Generated from Smithy shape ``com.amazonaws.opensearchserverless#SecurityConfigSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_opensearchserverless.types.security_config_summary

SecurityConfigSummaries: TypeAlias = list[
    "capo_opensearchserverless.types.security_config_summary.SecurityConfigSummary"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> SecurityConfigSummaries:
    import capo_opensearchserverless.types.security_config_summary

    out: SecurityConfigSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_opensearchserverless.types.security_config_summary._deserialize_aws_json_1_0(
                item
            )
        )
    return out
