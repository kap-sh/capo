"""Generated from Smithy shape ``com.amazonaws.qbusiness#ChatOutputStream``."""

from typing import TYPE_CHECKING, TypeAlias

import zapros
from typing_extensions import TypedDict

from capo_qbusiness._iter import AnyIterator
from capo_qbusiness._protocol.eventstream import Message
from capo_qbusiness.errors import (
    UnknownServiceError,
)
from capo_qbusiness.types._unknown import UnknownEvent

if TYPE_CHECKING:
    import capo_qbusiness.types.action_review_event
    import capo_qbusiness.types.auth_challenge_request_event
    import capo_qbusiness.types.failed_attachment_event
    import capo_qbusiness.types.metadata_event
    import capo_qbusiness.types.text_output_event


class ChatOutputStreamTextEventMember(TypedDict, closed=True):
    textEvent: "capo_qbusiness.types.text_output_event.TextOutputEvent"


class ChatOutputStreamMetadataEventMember(TypedDict, closed=True):
    metadataEvent: "capo_qbusiness.types.metadata_event.MetadataEvent"


class ChatOutputStreamActionReviewEventMember(TypedDict, closed=True):
    actionReviewEvent: "capo_qbusiness.types.action_review_event.ActionReviewEvent"


class ChatOutputStreamFailedAttachmentEventMember(TypedDict, closed=True):
    failedAttachmentEvent: (
        "capo_qbusiness.types.failed_attachment_event.FailedAttachmentEvent"
    )


class ChatOutputStreamAuthChallengeRequestEventMember(TypedDict, closed=True):
    authChallengeRequestEvent: (
        "capo_qbusiness.types.auth_challenge_request_event.AuthChallengeRequestEvent"
    )


_ChatOutputStream: TypeAlias = (
    ChatOutputStreamTextEventMember
    | ChatOutputStreamMetadataEventMember
    | ChatOutputStreamActionReviewEventMember
    | ChatOutputStreamFailedAttachmentEventMember
    | ChatOutputStreamAuthChallengeRequestEventMember
    | UnknownEvent
)
ChatOutputStream: TypeAlias = AnyIterator[_ChatOutputStream]


def _deserialize_event_json(
    message: Message, *, response: zapros.Response
) -> _ChatOutputStream:
    headers = message.headers
    message_type = headers.get(":message-type", "event")
    if message_type == "exception":
        exception_type = headers.get(":exception-type")
        raise UnknownServiceError(
            code=str(exception_type), message=None, response=response
        )
    if message_type == "error":
        error_code = headers.get(":error-code")
        error_message = headers.get(":error-message")
        raise UnknownServiceError(
            code=None if error_code is None else str(error_code),
            message=None if error_message is None else str(error_message),
            response=response,
        )
    event_type = headers.get(":event-type")
    match event_type:
        case "textEvent":
            import capo_qbusiness.types.text_output_event

            return {
                "textEvent": capo_qbusiness.types.text_output_event._deserialize_event_json(
                    message
                )
            }
        case "metadataEvent":
            import capo_qbusiness.types.metadata_event

            return {
                "metadataEvent": capo_qbusiness.types.metadata_event._deserialize_event_json(
                    message
                )
            }
        case "actionReviewEvent":
            import capo_qbusiness.types.action_review_event

            return {
                "actionReviewEvent": capo_qbusiness.types.action_review_event._deserialize_event_json(
                    message
                )
            }
        case "failedAttachmentEvent":
            import capo_qbusiness.types.failed_attachment_event

            return {
                "failedAttachmentEvent": capo_qbusiness.types.failed_attachment_event._deserialize_event_json(
                    message
                )
            }
        case "authChallengeRequestEvent":
            import capo_qbusiness.types.auth_challenge_request_event

            return {
                "authChallengeRequestEvent": capo_qbusiness.types.auth_challenge_request_event._deserialize_event_json(
                    message
                )
            }
        case str():
            return {"$unknown": {"name": event_type, "message": message}}
        case _:
            raise ValueError(
                f"ChatOutputStream: unrecognized event-type {event_type!r}"
            )
