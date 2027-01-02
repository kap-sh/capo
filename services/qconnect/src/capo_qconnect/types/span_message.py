"""Generated from Smithy shape ``com.amazonaws.qconnect#SpanMessage``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_qconnect.types.participant
    import capo_qconnect.types.span_message_value_list
    import capo_qconnect.types.uuid


class SpanMessage(TypedDict, closed=True):
    message_id: "capo_qconnect.types.uuid.Uuid"
    """<p>Unique message identifier</p>"""
    participant: "capo_qconnect.types.participant.Participant"
    """<p>Message source role</p>"""
    timestamp: "datetime.datetime"
    """<p>Message timestamp</p>"""
    values: "capo_qconnect.types.span_message_value_list.SpanMessageValueList"
    """<p>Message content values (text, tool use, tool result, reasoning)</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SpanMessage:
    out: SpanMessage = {}  # type: ignore[typeddict-item]
    if data.get("messageId") is not None:
        out["message_id"] = data["messageId"]
    else:
        out["message_id"] = ""
    if data.get("participant") is not None:
        out["participant"] = data["participant"]
    else:
        out["participant"] = ""
    if data.get("timestamp") is not None:
        import capo_qconnect.types._prelude.timestamp

        out["timestamp"] = capo_qconnect.types._prelude.timestamp._deserialize_json(
            data["timestamp"]
        )
    else:
        import datetime

        out["timestamp"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("values") is not None:
        import capo_qconnect.types.span_message_value_list

        out["values"] = capo_qconnect.types.span_message_value_list._deserialize_json(
            data["values"]
        )
    else:
        out["values"] = []
    return out


def _redact_sensitive(value: SpanMessage) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "values" in value:
        import capo_qconnect.types.span_message_value_list

        out["values"] = capo_qconnect.types.span_message_value_list._redact_sensitive(
            value["values"]
        )
    return out
