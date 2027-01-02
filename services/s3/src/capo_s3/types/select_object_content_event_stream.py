"""Generated from Smithy shape ``com.amazonaws.s3#SelectObjectContentEventStream``."""

from typing import TYPE_CHECKING, TypeAlias

import zapros
from typing_extensions import TypedDict

from capo_s3._iter import AnyIterator
from capo_s3._protocol.eventstream import Message
from capo_s3.errors import UnknownServiceError
from capo_s3.types._unknown import UnknownEvent

if TYPE_CHECKING:
    import capo_s3.types.continuation_event
    import capo_s3.types.end_event
    import capo_s3.types.progress_event
    import capo_s3.types.records_event
    import capo_s3.types.stats_event


class SelectObjectContentEventStreamRecordsMember(TypedDict, closed=True):
    Records: "capo_s3.types.records_event.RecordsEvent"


class SelectObjectContentEventStreamStatsMember(TypedDict, closed=True):
    Stats: "capo_s3.types.stats_event.StatsEvent"


class SelectObjectContentEventStreamProgressMember(TypedDict, closed=True):
    Progress: "capo_s3.types.progress_event.ProgressEvent"


class SelectObjectContentEventStreamContMember(TypedDict, closed=True):
    Cont: "capo_s3.types.continuation_event.ContinuationEvent"


class SelectObjectContentEventStreamEndMember(TypedDict, closed=True):
    End: "capo_s3.types.end_event.EndEvent"


_SelectObjectContentEventStream: TypeAlias = (
    SelectObjectContentEventStreamRecordsMember
    | SelectObjectContentEventStreamStatsMember
    | SelectObjectContentEventStreamProgressMember
    | SelectObjectContentEventStreamContMember
    | SelectObjectContentEventStreamEndMember
    | UnknownEvent
)
SelectObjectContentEventStream: TypeAlias = AnyIterator[_SelectObjectContentEventStream]


def _deserialize_event_xml(
    message: Message, *, response: zapros.Response
) -> _SelectObjectContentEventStream:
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
        case "Records":
            import capo_s3.types.records_event

            return {
                "Records": capo_s3.types.records_event._deserialize_event_xml(message)
            }
        case "Stats":
            import capo_s3.types.stats_event

            return {"Stats": capo_s3.types.stats_event._deserialize_event_xml(message)}
        case "Progress":
            import capo_s3.types.progress_event

            return {
                "Progress": capo_s3.types.progress_event._deserialize_event_xml(message)
            }
        case "Cont":
            import capo_s3.types.continuation_event

            return {
                "Cont": capo_s3.types.continuation_event._deserialize_event_xml(message)
            }
        case "End":
            import capo_s3.types.end_event

            return {"End": capo_s3.types.end_event._deserialize_event_xml(message)}
        case str():
            return {"$unknown": {"name": event_type, "message": message}}
        case _:
            raise ValueError(
                f"SelectObjectContentEventStream: unrecognized event-type {event_type!r}"
            )
