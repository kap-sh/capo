"""Generated from Smithy shape ``com.amazonaws.transcribestreaming#AudioStream``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_transcribe_streaming._iter import AnyIterator
from capo_transcribe_streaming.types._unknown import UnknownEvent

if TYPE_CHECKING:
    import capo_transcribe_streaming.types.audio_event
    import capo_transcribe_streaming.types.configuration_event


class AudioStreamAudioEventMember(TypedDict, closed=True):
    AudioEvent: "capo_transcribe_streaming.types.audio_event.AudioEvent"


class AudioStreamConfigurationEventMember(TypedDict, closed=True):
    ConfigurationEvent: (
        "capo_transcribe_streaming.types.configuration_event.ConfigurationEvent"
    )


_AudioStream: TypeAlias = (
    AudioStreamAudioEventMember | AudioStreamConfigurationEventMember | UnknownEvent
)
AudioStream: TypeAlias = AnyIterator[_AudioStream]


def _serialize_event_json(value: _AudioStream) -> bytes:
    match value:
        case {"$unknown": {"name": name}}:
            raise ValueError(f"AudioStream: cannot serialize unknown event {name!r}")
        case {"AudioEvent": payload}:
            import capo_transcribe_streaming.types.audio_event

            return capo_transcribe_streaming.types.audio_event._serialize_event_json(
                payload
            )
        case {"ConfigurationEvent": payload}:
            import capo_transcribe_streaming.types.configuration_event

            return capo_transcribe_streaming.types.configuration_event._serialize_event_json(
                payload
            )
        case _:
            raise ValueError(f"AudioStream: unrecognized variant {value!r}")
