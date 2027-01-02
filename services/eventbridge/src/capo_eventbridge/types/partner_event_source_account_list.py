"""Generated from Smithy shape ``com.amazonaws.eventbridge#PartnerEventSourceAccountList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_eventbridge.types.partner_event_source_account

PartnerEventSourceAccountList: TypeAlias = list[
    "capo_eventbridge.types.partner_event_source_account.PartnerEventSourceAccount"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> PartnerEventSourceAccountList:
    import capo_eventbridge.types.partner_event_source_account

    out: PartnerEventSourceAccountList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_eventbridge.types.partner_event_source_account._deserialize_aws_json_1_1(
                item
            )
        )
    return out
