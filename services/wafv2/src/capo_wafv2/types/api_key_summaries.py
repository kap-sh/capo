"""Generated from Smithy shape ``com.amazonaws.wafv2#APIKeySummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wafv2.types.api_key_summary

APIKeySummaries: TypeAlias = list["capo_wafv2.types.api_key_summary.APIKeySummary"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> APIKeySummaries:
    import capo_wafv2.types.api_key_summary

    out: APIKeySummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_wafv2.types.api_key_summary._deserialize_aws_json_1_1(item))
    return out
