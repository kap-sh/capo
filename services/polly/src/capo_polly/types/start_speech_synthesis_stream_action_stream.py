"""Generated from Smithy shape ``com.amazonaws.polly#StartSpeechSynthesisStreamActionStream``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_polly._iter import AnyIterator
from capo_polly.types._unknown import UnknownEvent

if TYPE_CHECKING:
    import capo_polly.types.close_stream_event
    import capo_polly.types.text_event


class StartSpeechSynthesisStreamActionStreamTextEventMember(TypedDict, closed=True):
    TextEvent: "capo_polly.types.text_event.TextEvent"


class StartSpeechSynthesisStreamActionStreamCloseStreamEventMember(
    TypedDict, closed=True
):
    CloseStreamEvent: "capo_polly.types.close_stream_event.CloseStreamEvent"


_StartSpeechSynthesisStreamActionStream: TypeAlias = (
    StartSpeechSynthesisStreamActionStreamTextEventMember
    | StartSpeechSynthesisStreamActionStreamCloseStreamEventMember
    | UnknownEvent
)
StartSpeechSynthesisStreamActionStream: TypeAlias = AnyIterator[
    _StartSpeechSynthesisStreamActionStream
]


def _serialize_event_json(value: _StartSpeechSynthesisStreamActionStream) -> bytes:
    match value:
        case {"$unknown": {"name": name}}:
            raise ValueError(
                f"StartSpeechSynthesisStreamActionStream: cannot serialize unknown event {name!r}"
            )
        case {"TextEvent": payload}:
            import capo_polly.types.text_event

            return capo_polly.types.text_event._serialize_event_json(payload)
        case {"CloseStreamEvent": payload}:
            import capo_polly.types.close_stream_event

            return capo_polly.types.close_stream_event._serialize_event_json(payload)
        case _:
            raise ValueError(
                f"StartSpeechSynthesisStreamActionStream: unrecognized variant {value!r}"
            )
