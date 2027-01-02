"""Generated from Smithy shape ``com.amazonaws.partnercentralaccount#BusinessPlanItemSummaryList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_account.types.business_plan_item_summary

BusinessPlanItemSummaryList: TypeAlias = list[
    "capo_partnercentral_account.types.business_plan_item_summary.BusinessPlanItemSummary"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> BusinessPlanItemSummaryList:
    import capo_partnercentral_account.types.business_plan_item_summary

    out: BusinessPlanItemSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_partnercentral_account.types.business_plan_item_summary._deserialize_aws_json_1_0(
                item
            )
        )
    return out


def _redact_sensitive(value: BusinessPlanItemSummaryList) -> list[Any]:
    import capo_partnercentral_account.types.business_plan_item_summary

    return [
        capo_partnercentral_account.types.business_plan_item_summary._redact_sensitive(
            item
        )
        for item in value
    ]
