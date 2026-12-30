"""Generated from Smithy shape ``com.amazonaws.qbusiness#ChatInputStream``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_qbusiness._iter import AnyIterator
from capo_qbusiness.types._unknown import UnknownEvent

if TYPE_CHECKING:
    import capo_qbusiness.types.action_execution_event
    import capo_qbusiness.types.attachment_input_event
    import capo_qbusiness.types.auth_challenge_response_event
    import capo_qbusiness.types.configuration_event
    import capo_qbusiness.types.end_of_input_event
    import capo_qbusiness.types.text_input_event


class ChatInputStreamConfigurationEventMember(TypedDict, closed=True):
    configurationEvent: "capo_qbusiness.types.configuration_event.ConfigurationEvent"


class ChatInputStreamTextEventMember(TypedDict, closed=True):
    textEvent: "capo_qbusiness.types.text_input_event.TextInputEvent"


class ChatInputStreamAttachmentEventMember(TypedDict, closed=True):
    attachmentEvent: "capo_qbusiness.types.attachment_input_event.AttachmentInputEvent"


class ChatInputStreamActionExecutionEventMember(TypedDict, closed=True):
    actionExecutionEvent: (
        "capo_qbusiness.types.action_execution_event.ActionExecutionEvent"
    )


class ChatInputStreamEndOfInputEventMember(TypedDict, closed=True):
    endOfInputEvent: "capo_qbusiness.types.end_of_input_event.EndOfInputEvent"


class ChatInputStreamAuthChallengeResponseEventMember(TypedDict, closed=True):
    authChallengeResponseEvent: (
        "capo_qbusiness.types.auth_challenge_response_event.AuthChallengeResponseEvent"
    )


_ChatInputStream: TypeAlias = (
    ChatInputStreamConfigurationEventMember
    | ChatInputStreamTextEventMember
    | ChatInputStreamAttachmentEventMember
    | ChatInputStreamActionExecutionEventMember
    | ChatInputStreamEndOfInputEventMember
    | ChatInputStreamAuthChallengeResponseEventMember
    | UnknownEvent
)
ChatInputStream: TypeAlias = AnyIterator[_ChatInputStream]


def serialize_event_json(value: _ChatInputStream) -> bytes:
    match value:
        case {"$unknown": {"name": name}}:
            raise ValueError(
                f"ChatInputStream: cannot serialize unknown event {name!r}"
            )
        case {"configurationEvent": payload}:
            import capo_qbusiness.types.configuration_event

            return capo_qbusiness.types.configuration_event.serialize_event_json(
                payload
            )
        case {"textEvent": payload}:
            import capo_qbusiness.types.text_input_event

            return capo_qbusiness.types.text_input_event.serialize_event_json(payload)
        case {"attachmentEvent": payload}:
            import capo_qbusiness.types.attachment_input_event

            return capo_qbusiness.types.attachment_input_event.serialize_event_json(
                payload
            )
        case {"actionExecutionEvent": payload}:
            import capo_qbusiness.types.action_execution_event

            return capo_qbusiness.types.action_execution_event.serialize_event_json(
                payload
            )
        case {"endOfInputEvent": payload}:
            import capo_qbusiness.types.end_of_input_event

            return capo_qbusiness.types.end_of_input_event.serialize_event_json(payload)
        case {"authChallengeResponseEvent": payload}:
            import capo_qbusiness.types.auth_challenge_response_event

            return (
                capo_qbusiness.types.auth_challenge_response_event.serialize_event_json(
                    payload
                )
            )
        case _:
            raise ValueError(f"ChatInputStream: unrecognized variant {value!r}")
