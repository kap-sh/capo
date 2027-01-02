"""Generated from Smithy shape ``com.amazonaws.eventbridgev2#PutEventsResultEntryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_eventbridgev2.types.put_events_result_entry

PutEventsResultEntryList: TypeAlias = list[
    "capo_eventbridgev2.types.put_events_result_entry.PutEventsResultEntry"
]


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> PutEventsResultEntryList:
    import capo_eventbridgev2.types.put_events_result_entry

    out: PutEventsResultEntryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_eventbridgev2.types.put_events_result_entry._deserialize_cbor(item)
        )
    return out
