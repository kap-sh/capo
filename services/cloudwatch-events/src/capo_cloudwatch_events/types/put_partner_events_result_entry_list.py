"""Generated from Smithy shape ``com.amazonaws.cloudwatchevents#PutPartnerEventsResultEntryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatch_events.types.put_partner_events_result_entry

PutPartnerEventsResultEntryList: TypeAlias = list[
    "capo_cloudwatch_events.types.put_partner_events_result_entry.PutPartnerEventsResultEntry"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> PutPartnerEventsResultEntryList:
    import capo_cloudwatch_events.types.put_partner_events_result_entry

    out: PutPartnerEventsResultEntryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cloudwatch_events.types.put_partner_events_result_entry._deserialize_aws_json_1_1(
                item
            )
        )
    return out
