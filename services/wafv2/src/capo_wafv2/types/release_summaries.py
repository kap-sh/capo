"""Generated from Smithy shape ``com.amazonaws.wafv2#ReleaseSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wafv2.types.release_summary

ReleaseSummaries: TypeAlias = list["capo_wafv2.types.release_summary.ReleaseSummary"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ReleaseSummaries:
    import capo_wafv2.types.release_summary

    out: ReleaseSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_wafv2.types.release_summary._deserialize_aws_json_1_1(item))
    return out
