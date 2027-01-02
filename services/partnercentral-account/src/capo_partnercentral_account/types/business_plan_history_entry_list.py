"""Generated from Smithy shape ``com.amazonaws.partnercentralaccount#BusinessPlanHistoryEntryList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_account.types.business_plan_history_entry

BusinessPlanHistoryEntryList: TypeAlias = list[
    "capo_partnercentral_account.types.business_plan_history_entry.BusinessPlanHistoryEntry"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> BusinessPlanHistoryEntryList:
    import capo_partnercentral_account.types.business_plan_history_entry

    out: BusinessPlanHistoryEntryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_partnercentral_account.types.business_plan_history_entry._deserialize_aws_json_1_0(
                item
            )
        )
    return out


def _redact_sensitive(value: BusinessPlanHistoryEntryList) -> list[Any]:
    import capo_partnercentral_account.types.business_plan_history_entry

    return [
        capo_partnercentral_account.types.business_plan_history_entry._redact_sensitive(
            item
        )
        for item in value
    ]
