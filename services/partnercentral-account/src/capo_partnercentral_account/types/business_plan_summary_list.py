"""Generated from Smithy shape ``com.amazonaws.partnercentralaccount#BusinessPlanSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_account.types.business_plan_summary

BusinessPlanSummaryList: TypeAlias = list[
    "capo_partnercentral_account.types.business_plan_summary.BusinessPlanSummary"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> BusinessPlanSummaryList:
    import capo_partnercentral_account.types.business_plan_summary

    out: BusinessPlanSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_partnercentral_account.types.business_plan_summary._deserialize_aws_json_1_0(
                item
            )
        )
    return out
