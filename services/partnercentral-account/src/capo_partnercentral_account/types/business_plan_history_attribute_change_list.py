"""Generated from Smithy shape ``com.amazonaws.partnercentralaccount#BusinessPlanHistoryAttributeChangeList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_account.types.business_plan_history_attribute_change

BusinessPlanHistoryAttributeChangeList: TypeAlias = list[
    "capo_partnercentral_account.types.business_plan_history_attribute_change.BusinessPlanHistoryAttributeChange"
]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: BusinessPlanHistoryAttributeChangeList) -> list:
    import capo_partnercentral_account.types.business_plan_history_attribute_change

    out: list = []
    for item in value:
        out.append(
            capo_partnercentral_account.types.business_plan_history_attribute_change.serialize_aws_json_1_0(
                item
            )
        )
    return out


def deserialize_aws_json_1_0(data: list) -> BusinessPlanHistoryAttributeChangeList:
    import capo_partnercentral_account.types.business_plan_history_attribute_change

    out: BusinessPlanHistoryAttributeChangeList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_partnercentral_account.types.business_plan_history_attribute_change.deserialize_aws_json_1_0(
                item
            )
        )
    return out


def redact_sensitive(value: BusinessPlanHistoryAttributeChangeList) -> list[Any]:
    import capo_partnercentral_account.types.business_plan_history_attribute_change

    return [
        capo_partnercentral_account.types.business_plan_history_attribute_change.redact_sensitive(
            item
        )
        for item in value
    ]
