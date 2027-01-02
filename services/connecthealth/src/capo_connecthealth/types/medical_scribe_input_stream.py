"""Generated from Smithy shape ``com.amazonaws.connecthealth#MedicalScribeInputStream``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_connecthealth._iter import AnyIterator
from capo_connecthealth.types._unknown import UnknownEvent

if TYPE_CHECKING:
    import capo_connecthealth.types.medical_scribe_audio_event
    import capo_connecthealth.types.medical_scribe_binary_audio_event
    import capo_connecthealth.types.medical_scribe_configuration_event
    import capo_connecthealth.types.medical_scribe_session_control_event


class MedicalScribeInputStreamAudioEventMember(TypedDict, closed=True):
    audioEvent: (
        "capo_connecthealth.types.medical_scribe_audio_event.MedicalScribeAudioEvent"
    )


class MedicalScribeInputStreamBinaryAudioEventMember(TypedDict, closed=True):
    binaryAudioEvent: "capo_connecthealth.types.medical_scribe_binary_audio_event.MedicalScribeBinaryAudioEvent"


class MedicalScribeInputStreamSessionControlEventMember(TypedDict, closed=True):
    sessionControlEvent: "capo_connecthealth.types.medical_scribe_session_control_event.MedicalScribeSessionControlEvent"


class MedicalScribeInputStreamConfigurationEventMember(TypedDict, closed=True):
    configurationEvent: "capo_connecthealth.types.medical_scribe_configuration_event.MedicalScribeConfigurationEvent"


_MedicalScribeInputStream: TypeAlias = (
    MedicalScribeInputStreamAudioEventMember
    | MedicalScribeInputStreamBinaryAudioEventMember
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
        case {"audioEvent": payload}:
            import capo_connecthealth.types.medical_scribe_audio_event

            return capo_connecthealth.types.medical_scribe_audio_event._serialize_event_json(
                payload
            )
        case {"binaryAudioEvent": payload}:
            import capo_connecthealth.types.medical_scribe_binary_audio_event

            return capo_connecthealth.types.medical_scribe_binary_audio_event._serialize_event_json(
                payload
            )
        case {"sessionControlEvent": payload}:
            import capo_connecthealth.types.medical_scribe_session_control_event

            return capo_connecthealth.types.medical_scribe_session_control_event._serialize_event_json(
                payload
            )
        case {"configurationEvent": payload}:
            import capo_connecthealth.types.medical_scribe_configuration_event

            return capo_connecthealth.types.medical_scribe_configuration_event._serialize_event_json(
                payload
            )
        case _:
            raise ValueError(
                f"MedicalScribeInputStream: unrecognized variant {value!r}"
            )
