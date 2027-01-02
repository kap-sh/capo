"""Generated from Smithy shape ``com.amazonaws.transcribestreaming#MedicalScribeInputStream``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_transcribe_streaming._iter import AnyIterator
from capo_transcribe_streaming.types._unknown import UnknownEvent

if TYPE_CHECKING:
    import capo_transcribe_streaming.types.medical_scribe_audio_event
    import capo_transcribe_streaming.types.medical_scribe_configuration_event
    import capo_transcribe_streaming.types.medical_scribe_session_control_event


class MedicalScribeInputStreamAudioEventMember(TypedDict, closed=True):
    AudioEvent: "capo_transcribe_streaming.types.medical_scribe_audio_event.MedicalScribeAudioEvent"


class MedicalScribeInputStreamSessionControlEventMember(TypedDict, closed=True):
    SessionControlEvent: "capo_transcribe_streaming.types.medical_scribe_session_control_event.MedicalScribeSessionControlEvent"


class MedicalScribeInputStreamConfigurationEventMember(TypedDict, closed=True):
    ConfigurationEvent: "capo_transcribe_streaming.types.medical_scribe_configuration_event.MedicalScribeConfigurationEvent"


_MedicalScribeInputStream: TypeAlias = (
    MedicalScribeInputStreamAudioEventMember
    | MedicalScribeInputStreamSessionControlEventMember
    | MedicalScribeInputStreamConfigurationEventMember
    | UnknownEvent
)
MedicalScribeInputStream: TypeAlias = AnyIterator[_MedicalScribeInputStream]


def _serialize_event_json(value: _MedicalScribeInputStream) -> bytes:
    match value:
        case {"$unknown": {"name": name}}:
            raise ValueError(
                f"MedicalScribeInputStream: cannot serialize unknown event {name!r}"
            )
        case {"AudioEvent": payload}:
            import capo_transcribe_streaming.types.medical_scribe_audio_event

            return capo_transcribe_streaming.types.medical_scribe_audio_event._serialize_event_json(
                payload
            )
        case {"SessionControlEvent": payload}:
            import capo_transcribe_streaming.types.medical_scribe_session_control_event

            return capo_transcribe_streaming.types.medical_scribe_session_control_event._serialize_event_json(
                payload
            )
        case {"ConfigurationEvent": payload}:
            import capo_transcribe_streaming.types.medical_scribe_configuration_event

            return capo_transcribe_streaming.types.medical_scribe_configuration_event._serialize_event_json(
                payload
            )
        case _:
            raise ValueError(
                f"MedicalScribeInputStream: unrecognized variant {value!r}"
            )
