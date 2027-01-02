"""Generated from Smithy shape ``com.amazonaws.qconnect#SpanList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_qconnect.types.span

SpanList: TypeAlias = list["capo_qconnect.types.span.Span"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SpanList:
    import capo_qconnect.types.span

    out: SpanList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_qconnect.types.span._deserialize_json(item))
    return out


def _redact_sensitive(value: SpanList) -> list[Any]:
    import capo_qconnect.types.span

    return [capo_qconnect.types.span._redact_sensitive(item) for item in value]
