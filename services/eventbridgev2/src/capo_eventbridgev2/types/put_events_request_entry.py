"""Generated from Smithy shape ``com.amazonaws.eventbridgev2#PutEventsRequestEntry``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eventbridgev2.types.detail_type
    import capo_eventbridgev2.types.event_detail
    import capo_eventbridgev2.types.put_events_resource_list
    import capo_eventbridgev2.types.put_events_system_metadata
    import capo_eventbridgev2.types.source
    import capo_eventbridgev2.types.timestamp


class PutEventsRequestEntry(TypedDict, closed=True):
    source: "capo_eventbridgev2.types.source.Source"
    """<p>The source of the event. The <code>aws.</code> value prefix is service-reserved and cannot be used as a value.</p>"""
    detail_type: "capo_eventbridgev2.types.detail_type.DetailType"
    """<p>Free-form detail-type classifying an event within its source.</p>"""
    detail: NotRequired["capo_eventbridgev2.types.event_detail.EventDetail"]
    """<p>The event payload, as a valid JSON string.</p>"""
    resources: NotRequired[
        "capo_eventbridgev2.types.put_events_resource_list.PutEventsResourceList"
    ]
    """<p>ARNs of resources the event concerns. Included in the event delivered to subscribers.</p>"""
    time: NotRequired["capo_eventbridgev2.types.timestamp.Timestamp"]
    """<p>The time the event occurred. Defaults to the time the service receives the event when omitted.</p>"""
    system_metadata: NotRequired[
        "capo_eventbridgev2.types.put_events_system_metadata.PutEventsSystemMetadata"
    ]
    """<p>System metadata for PutEvents entries. ContentType is not applicable (always application/eventbridge+json, set server-side).</p>"""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: PutEventsRequestEntry) -> dict:
    out: dict = {}
    out["Source"] = value["source"]
    out["DetailType"] = value["detail_type"]
    if "detail" in value:
        out["Detail"] = value["detail"]
    if "resources" in value:
        import capo_eventbridgev2.types.put_events_resource_list

        out["Resources"] = (
            capo_eventbridgev2.types.put_events_resource_list._serialize_cbor(
                value["resources"]
            )
        )
    if "time" in value:
        import capo_eventbridgev2.types.timestamp

        out["Time"] = capo_eventbridgev2.types.timestamp._serialize_cbor(value["time"])
    if "system_metadata" in value:
        import capo_eventbridgev2.types.put_events_system_metadata

        out["SystemMetadata"] = (
            capo_eventbridgev2.types.put_events_system_metadata._serialize_cbor(
                value["system_metadata"]
            )
        )
    return out


def _redact_sensitive(value: PutEventsRequestEntry) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "detail" in value:
        out["detail"] = "*** Sensitive Data Redacted ***"
    return out
