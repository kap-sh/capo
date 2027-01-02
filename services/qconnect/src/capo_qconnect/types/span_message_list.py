"""Generated from Smithy shape ``com.amazonaws.qconnect#SpanMessageList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_qconnect.types.span_message

SpanMessageList: TypeAlias = list["capo_qconnect.types.span_message.SpanMessage"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SpanMessageList:
    import capo_qconnect.types.span_message

    out: SpanMessageList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_qconnect.types.span_message._deserialize_json(item))
    return out


def _redact_sensitive(value: SpanMessageList) -> list[Any]:
    import capo_qconnect.types.span_message

    return [capo_qconnect.types.span_message._redact_sensitive(item) for item in value]
