"""Generated from Smithy shape ``com.amazonaws.eventbridgev2#PutRawEventsRequestEntryList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_eventbridgev2.types.put_raw_events_request_entry

PutRawEventsRequestEntryList: TypeAlias = list[
    "capo_eventbridgev2.types.put_raw_events_request_entry.PutRawEventsRequestEntry"
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: PutRawEventsRequestEntryList) -> list:
    import capo_eventbridgev2.types.put_raw_events_request_entry

    out: list = []
    for item in value:
        out.append(
            capo_eventbridgev2.types.put_raw_events_request_entry._serialize_cbor(item)
        )
    return out


def _redact_sensitive(value: PutRawEventsRequestEntryList) -> list[Any]:
    import capo_eventbridgev2.types.put_raw_events_request_entry

    return [
        capo_eventbridgev2.types.put_raw_events_request_entry._redact_sensitive(item)
        for item in value
    ]
