"""Generated from Smithy shape ``com.amazonaws.partnercentralaccount#BusinessPlanHistoryEntryList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_account.types.business_plan_history_entry

BusinessPlanHistoryEntryList: TypeAlias = list[
    "capo_partnercentral_account.types.business_plan_history_entry.BusinessPlanHistoryEntry"
]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: BusinessPlanHistoryEntryList) -> list:
    import capo_partnercentral_account.types.business_plan_history_entry

    out: list = []
    for item in value:
        out.append(
            capo_partnercentral_account.types.business_plan_history_entry.serialize_aws_json_1_0(
                item
            )
        )
    return out


def deserialize_aws_json_1_0(data: list) -> BusinessPlanHistoryEntryList:
    import capo_partnercentral_account.types.business_plan_history_entry

    out: BusinessPlanHistoryEntryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_partnercentral_account.types.business_plan_history_entry.deserialize_aws_json_1_0(
                item
            )
        )
    return out


def redact_sensitive(value: BusinessPlanHistoryEntryList) -> list[Any]:
    import capo_partnercentral_account.types.business_plan_history_entry

    return [
        capo_partnercentral_account.types.business_plan_history_entry.redact_sensitive(
            item
        )
        for item in value
    ]
