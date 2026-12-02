"""Generated from Smithy shape ``com.amazonaws.context#AgenticRetrieveTraceEvent``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

from capo_context.errors import DeserializationError

if TYPE_CHECKING:
    import datetime

    import capo_context.types.agentic_retrieve_trace_event_attributes
    import capo_context.types.trace_event_id


class AgenticRetrieveTraceEvent(TypedDict, closed=True):
    id: "capo_context.types.trace_event_id.TraceEventId"
    """<p>Unique identifier for the event.</p>"""
    occurred_at: "datetime.datetime"
    """<p>When the event occurred.</p>"""
    attributes: "capo_context.types.agentic_retrieve_trace_event_attributes.AgenticRetrieveTraceEventAttributes"
    """<p>The step that the event reports on, the status of the step, and what happened in it.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: AgenticRetrieveTraceEvent) -> dict:
    out: dict = {}
    out["id"] = value["id"]
    import capo_context.types._prelude.timestamp

    out["occurredAt"] = capo_context.types._prelude.timestamp.serialize_cbor(
        value["occurred_at"]
    )
    import capo_context.types.agentic_retrieve_trace_event_attributes

    out["attributes"] = (
        capo_context.types.agentic_retrieve_trace_event_attributes.serialize_cbor(
            value["attributes"]
        )
    )
    return out


def deserialize_cbor(data: dict) -> AgenticRetrieveTraceEvent:
    out: AgenticRetrieveTraceEvent = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    else:
        out["id"] = ""
    if data.get("occurredAt") is not None:
        import capo_context.types._prelude.timestamp

        out["occurred_at"] = capo_context.types._prelude.timestamp.deserialize_cbor(
            data["occurredAt"]
        )
    else:
        import datetime

        out["occurred_at"] = datetime.datetime.fromtimestamp(
            0, tz=datetime.timezone.utc
        )
    if data.get("attributes") is not None:
        import capo_context.types.agentic_retrieve_trace_event_attributes

        out["attributes"] = (
            capo_context.types.agentic_retrieve_trace_event_attributes.deserialize_cbor(
                data["attributes"]
            )
        )
    else:
        raise DeserializationError("AgenticRetrieveTraceEvent.attributes required")
    return out


def redact_sensitive(value: AgenticRetrieveTraceEvent) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "attributes" in value:
        import capo_context.types.agentic_retrieve_trace_event_attributes

        out["attributes"] = (
            capo_context.types.agentic_retrieve_trace_event_attributes.redact_sensitive(
                value["attributes"]
            )
        )
    return out
