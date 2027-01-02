"""Generated from Smithy shape ``com.amazonaws.eventbridgev2#PutRawEventsRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eventbridgev2.types.deduplication_configuration
    import capo_eventbridgev2.types.event_bus_arn
    import capo_eventbridgev2.types.put_raw_events_request_entry_list
    import capo_eventbridgev2.types.schema_registry_configuration


class PutRawEventsRequest(TypedDict, closed=True):
    event_bus_arn: "capo_eventbridgev2.types.event_bus_arn.EventBusArn"
    """<p>The Amazon Resource Name (ARN) that uniquely identifies an event bus.</p>"""
    entries: "capo_eventbridgev2.types.put_raw_events_request_entry_list.PutRawEventsRequestEntryList"
    """<p>List of event entries to publish. Must contain at least one entry.</p>"""
    schema_registry_configuration: NotRequired[
        "capo_eventbridgev2.types.schema_registry_configuration.SchemaRegistryConfiguration"
    ]
    """<p>Schema-registry settings for encoding open-format (Avro/Protobuf) events. Required for open-format entries; ignored for JSON entries. The registry is read with the caller's credentials, so the caller needs read access to the registry it references.</p>"""
    deduplication_configuration: NotRequired[
        "capo_eventbridgev2.types.deduplication_configuration.DeduplicationConfiguration"
    ]
    """<p>Request-level deduplication settings, applied to every entry in the batch.</p>"""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: PutRawEventsRequest) -> dict:
    out: dict = {}
    out["EventBusArn"] = value["event_bus_arn"]
    import capo_eventbridgev2.types.put_raw_events_request_entry_list

    out["Entries"] = (
        capo_eventbridgev2.types.put_raw_events_request_entry_list._serialize_cbor(
            value["entries"]
        )
    )
    if "schema_registry_configuration" in value:
        import capo_eventbridgev2.types.schema_registry_configuration

        out["SchemaRegistryConfiguration"] = (
            capo_eventbridgev2.types.schema_registry_configuration._serialize_cbor(
                value["schema_registry_configuration"]
            )
        )
    if "deduplication_configuration" in value:
        import capo_eventbridgev2.types.deduplication_configuration

        out["DeduplicationConfiguration"] = (
            capo_eventbridgev2.types.deduplication_configuration._serialize_cbor(
                value["deduplication_configuration"]
            )
        )
    return out


def _redact_sensitive(value: PutRawEventsRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "entries" in value:
        import capo_eventbridgev2.types.put_raw_events_request_entry_list

        out["entries"] = (
            capo_eventbridgev2.types.put_raw_events_request_entry_list._redact_sensitive(
                value["entries"]
            )
        )
    return out
