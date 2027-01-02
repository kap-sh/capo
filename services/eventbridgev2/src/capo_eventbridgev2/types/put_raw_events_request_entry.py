"""Generated from Smithy shape ``com.amazonaws.eventbridgev2#PutRawEventsRequestEntry``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eventbridgev2.types.event_data
    import capo_eventbridgev2.types.event_metadata_map
    import capo_eventbridgev2.types.put_raw_events_system_metadata


class PutRawEventsRequestEntry(TypedDict, closed=True):
    data: "capo_eventbridgev2.types.event_data.EventData"
    """<p>The event data as a base64-encoded blob. Supports binary formats.</p>"""
    metadata: NotRequired[
        "capo_eventbridgev2.types.event_metadata_map.EventMetadataMap"
    ]
    """<p>Metadata key-value pairs you define. Keys must be 1-128 characters and must not contain "/".</p>"""
    system_metadata: "capo_eventbridgev2.types.put_raw_events_system_metadata.PutRawEventsSystemMetadata"
    """<p>Structured system metadata with defined properties.</p>"""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: PutRawEventsRequestEntry) -> dict:
    out: dict = {}
    import capo_eventbridgev2.types.event_data

    out["Data"] = capo_eventbridgev2.types.event_data._serialize_cbor(value["data"])
    if "metadata" in value:
        import capo_eventbridgev2.types.event_metadata_map

        out["Metadata"] = capo_eventbridgev2.types.event_metadata_map._serialize_cbor(
            value["metadata"]
        )
    import capo_eventbridgev2.types.put_raw_events_system_metadata

    out["SystemMetadata"] = (
        capo_eventbridgev2.types.put_raw_events_system_metadata._serialize_cbor(
            value["system_metadata"]
        )
    )
    return out


def _redact_sensitive(value: PutRawEventsRequestEntry) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "data" in value:
        out["data"] = "*** Sensitive Data Redacted ***"
    if "metadata" in value:
        import capo_eventbridgev2.types.event_metadata_map

        out["metadata"] = capo_eventbridgev2.types.event_metadata_map._redact_sensitive(
            value["metadata"]
        )
    return out
