"""Generated from Smithy shape ``com.amazonaws.lexruntimev2#StartConversationRequestEventStream``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_lex_runtime_v2._iter import AnyIterator
from capo_lex_runtime_v2.types._unknown import UnknownEvent

if TYPE_CHECKING:
    import capo_lex_runtime_v2.types.audio_input_event
    import capo_lex_runtime_v2.types.configuration_event
    import capo_lex_runtime_v2.types.disconnection_event
    import capo_lex_runtime_v2.types.dtmf_input_event
    import capo_lex_runtime_v2.types.playback_completion_event
    import capo_lex_runtime_v2.types.text_input_event


class StartConversationRequestEventStreamConfigurationEventMember(
    TypedDict, closed=True
):
    ConfigurationEvent: (
        "capo_lex_runtime_v2.types.configuration_event.ConfigurationEvent"
    )


class StartConversationRequestEventStreamAudioInputEventMember(TypedDict, closed=True):
    AudioInputEvent: "capo_lex_runtime_v2.types.audio_input_event.AudioInputEvent"


class StartConversationRequestEventStreamDTMFInputEventMember(TypedDict, closed=True):
    DTMFInputEvent: "capo_lex_runtime_v2.types.dtmf_input_event.DTMFInputEvent"


class StartConversationRequestEventStreamTextInputEventMember(TypedDict, closed=True):
    TextInputEvent: "capo_lex_runtime_v2.types.text_input_event.TextInputEvent"


class StartConversationRequestEventStreamPlaybackCompletionEventMember(
    TypedDict, closed=True
):
    PlaybackCompletionEvent: (
        "capo_lex_runtime_v2.types.playback_completion_event.PlaybackCompletionEvent"
    )


class StartConversationRequestEventStreamDisconnectionEventMember(
    TypedDict, closed=True
):
    DisconnectionEvent: (
        "capo_lex_runtime_v2.types.disconnection_event.DisconnectionEvent"
    )


_StartConversationRequestEventStream: TypeAlias = (
    StartConversationRequestEventStreamConfigurationEventMember
    | StartConversationRequestEventStreamAudioInputEventMember
    | StartConversationRequestEventStreamDTMFInputEventMember
    | StartConversationRequestEventStreamTextInputEventMember
    | StartConversationRequestEventStreamPlaybackCompletionEventMember
    | StartConversationRequestEventStreamDisconnectionEventMember
    | UnknownEvent
)
StartConversationRequestEventStream: TypeAlias = AnyIterator[
    _StartConversationRequestEventStream
]


def _serialize_event_json(value: _StartConversationRequestEventStream) -> bytes:
    match value:
        case {"$unknown": {"name": name}}:
            raise ValueError(
                f"StartConversationRequestEventStream: cannot serialize unknown event {name!r}"
            )
        case {"ConfigurationEvent": payload}:
            import capo_lex_runtime_v2.types.configuration_event

            return capo_lex_runtime_v2.types.configuration_event._serialize_event_json(
                payload
            )
        case {"AudioInputEvent": payload}:
            import capo_lex_runtime_v2.types.audio_input_event

            return capo_lex_runtime_v2.types.audio_input_event._serialize_event_json(
                payload
            )
        case {"DTMFInputEvent": payload}:
            import capo_lex_runtime_v2.types.dtmf_input_event

            return capo_lex_runtime_v2.types.dtmf_input_event._serialize_event_json(
                payload
            )
        case {"TextInputEvent": payload}:
            import capo_lex_runtime_v2.types.text_input_event

            return capo_lex_runtime_v2.types.text_input_event._serialize_event_json(
                payload
            )
        case {"PlaybackCompletionEvent": payload}:
            import capo_lex_runtime_v2.types.playback_completion_event

            return capo_lex_runtime_v2.types.playback_completion_event._serialize_event_json(
                payload
            )
        case {"DisconnectionEvent": payload}:
            import capo_lex_runtime_v2.types.disconnection_event

            return capo_lex_runtime_v2.types.disconnection_event._serialize_event_json(
                payload
            )
        case _:
            raise ValueError(
                f"StartConversationRequestEventStream: unrecognized variant {value!r}"
            )
