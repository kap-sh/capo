"""Generated from Smithy shape ``com.amazonaws.support#TrustedAdvisorCheckSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_support.types.trusted_advisor_check_summary

TrustedAdvisorCheckSummaryList: TypeAlias = list[
    "capo_support.types.trusted_advisor_check_summary.TrustedAdvisorCheckSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> TrustedAdvisorCheckSummaryList:
    import capo_support.types.trusted_advisor_check_summary

    out: TrustedAdvisorCheckSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_support.types.trusted_advisor_check_summary._deserialize_aws_json_1_1(
                item
            )
        )
    return out
