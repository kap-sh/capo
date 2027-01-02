"""Generated from Smithy shape ``com.amazonaws.partnercentralaccount#BusinessPlanItemKeywordList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_account.types.business_plan_item_keyword

BusinessPlanItemKeywordList: TypeAlias = list[
    "capo_partnercentral_account.types.business_plan_item_keyword.BusinessPlanItemKeyword"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: BusinessPlanItemKeywordList) -> list:
    return list(value)


def _deserialize_aws_json_1_0(data: list) -> BusinessPlanItemKeywordList:
    return [item for item in data if item is not None]
