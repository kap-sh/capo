"""Generated from Smithy shape ``com.amazonaws.partnercentralaccount#BusinessPlanItemIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_account.types.business_plan_item_id

BusinessPlanItemIdList: TypeAlias = list[
    "capo_partnercentral_account.types.business_plan_item_id.BusinessPlanItemId"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: BusinessPlanItemIdList) -> list:
    return list(value)


def _deserialize_aws_json_1_0(data: list) -> BusinessPlanItemIdList:
    return [item for item in data if item is not None]
