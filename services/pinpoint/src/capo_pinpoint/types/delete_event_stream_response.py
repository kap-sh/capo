"""Generated from Smithy shape ``com.amazonaws.pinpoint#DeleteEventStreamResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.event_stream


class DeleteEventStreamResponse(TypedDict, closed=True):
    event_stream: NotRequired["capo_pinpoint.types.event_stream.EventStream"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DeleteEventStreamResponse:
    out: DeleteEventStreamResponse = {}  # type: ignore[typeddict-item]
    if data.get("EventStream") is not None:
        import capo_pinpoint.types.event_stream

        out["event_stream"] = capo_pinpoint.types.event_stream._deserialize_json(
            data["EventStream"]
        )
    return out
