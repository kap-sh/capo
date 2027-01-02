"""Generated from Smithy shape ``com.amazonaws.xray#SpanList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_xray.types.span

SpanList: TypeAlias = list["capo_xray.types.span.Span"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SpanList:
    import capo_xray.types.span

    out: SpanList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_xray.types.span._deserialize_json(item))
    return out
