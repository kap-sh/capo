"""Generated from Smithy shape ``com.amazonaws.bedrockruntime#InvokeModelWithBidirectionalStreamOutput``."""

from typing import TYPE_CHECKING, TypeAlias

import zapros
from typing_extensions import TypedDict

from capo_bedrock_runtime._iter import AnyIterator
from capo_bedrock_runtime._protocol.eventstream import Message
from capo_bedrock_runtime.errors import (
    UnknownServiceError,
)
from capo_bedrock_runtime.types._unknown import UnknownEvent

if TYPE_CHECKING:
    import capo_bedrock_runtime.errors.internal_server_exception
    import capo_bedrock_runtime.errors.model_stream_error_exception
    import capo_bedrock_runtime.errors.model_timeout_exception
    import capo_bedrock_runtime.errors.service_unavailable_exception
    import capo_bedrock_runtime.errors.throttling_exception
    import capo_bedrock_runtime.errors.validation_exception
    import capo_bedrock_runtime.types.bidirectional_output_payload_part


class InvokeModelWithBidirectionalStreamOutputChunkMember(TypedDict, closed=True):
    chunk: "capo_bedrock_runtime.types.bidirectional_output_payload_part.BidirectionalOutputPayloadPart"


class InvokeModelWithBidirectionalStreamOutputInternalServerExceptionMember(
    TypedDict, closed=True
):
    internalServerException: (
        "capo_bedrock_runtime.errors.internal_server_exception.InternalServerException_"
    )


class InvokeModelWithBidirectionalStreamOutputModelStreamErrorExceptionMember(
    TypedDict, closed=True
):
    modelStreamErrorException: "capo_bedrock_runtime.errors.model_stream_error_exception.ModelStreamErrorException_"


class InvokeModelWithBidirectionalStreamOutputValidationExceptionMember(
    TypedDict, closed=True
):
    validationException: (
        "capo_bedrock_runtime.errors.validation_exception.ValidationException_"
    )


class InvokeModelWithBidirectionalStreamOutputThrottlingExceptionMember(
    TypedDict, closed=True
):
    throttlingException: (
        "capo_bedrock_runtime.errors.throttling_exception.ThrottlingException_"
    )


class InvokeModelWithBidirectionalStreamOutputModelTimeoutExceptionMember(
    TypedDict, closed=True
):
    modelTimeoutException: (
        "capo_bedrock_runtime.errors.model_timeout_exception.ModelTimeoutException_"
    )


class InvokeModelWithBidirectionalStreamOutputServiceUnavailableExceptionMember(
    TypedDict, closed=True
):
    serviceUnavailableException: "capo_bedrock_runtime.errors.service_unavailable_exception.ServiceUnavailableException_"


_InvokeModelWithBidirectionalStreamOutput: TypeAlias = (
    InvokeModelWithBidirectionalStreamOutputChunkMember
    | InvokeModelWithBidirectionalStreamOutputInternalServerExceptionMember
    | InvokeModelWithBidirectionalStreamOutputModelStreamErrorExceptionMember
    | InvokeModelWithBidirectionalStreamOutputValidationExceptionMember
    | InvokeModelWithBidirectionalStreamOutputThrottlingExceptionMember
    | InvokeModelWithBidirectionalStreamOutputModelTimeoutExceptionMember
    | InvokeModelWithBidirectionalStreamOutputServiceUnavailableExceptionMember
    | UnknownEvent
)
InvokeModelWithBidirectionalStreamOutput: TypeAlias = AnyIterator[
    _InvokeModelWithBidirectionalStreamOutput
]


def _deserialize_event_json(
    message: Message, *, response: zapros.Response
) -> _InvokeModelWithBidirectionalStreamOutput:
    headers = message.headers
    message_type = headers.get(":message-type", "event")
    if message_type == "exception":
        exception_type = headers.get(":exception-type")
        match exception_type:
            case "internalServerException":
                import capo_bedrock_runtime.errors.internal_server_exception

                data = capo_bedrock_runtime.errors.internal_server_exception._deserialize_event_json(
                    message
                )
                raise capo_bedrock_runtime.errors.internal_server_exception.InternalServerException(
                    data, message=data.get("message"), response=response
                )
            case "modelStreamErrorException":
                import capo_bedrock_runtime.errors.model_stream_error_exception

                data = capo_bedrock_runtime.errors.model_stream_error_exception._deserialize_event_json(
                    message
                )
                raise capo_bedrock_runtime.errors.model_stream_error_exception.ModelStreamErrorException(
                    data, message=data.get("message"), response=response
                )
            case "validationException":
                import capo_bedrock_runtime.errors.validation_exception

                data = capo_bedrock_runtime.errors.validation_exception._deserialize_event_json(
                    message
                )
                raise capo_bedrock_runtime.errors.validation_exception.ValidationException(
                    data, message=data.get("message"), response=response
                )
            case "throttlingException":
                import capo_bedrock_runtime.errors.throttling_exception

                data = capo_bedrock_runtime.errors.throttling_exception._deserialize_event_json(
                    message
                )
                raise capo_bedrock_runtime.errors.throttling_exception.ThrottlingException(
                    data, message=data.get("message"), response=response
                )
            case "modelTimeoutException":
                import capo_bedrock_runtime.errors.model_timeout_exception

                data = capo_bedrock_runtime.errors.model_timeout_exception._deserialize_event_json(
                    message
                )
                raise capo_bedrock_runtime.errors.model_timeout_exception.ModelTimeoutException(
                    data, message=data.get("message"), response=response
                )
            case "serviceUnavailableException":
                import capo_bedrock_runtime.errors.service_unavailable_exception

                data = capo_bedrock_runtime.errors.service_unavailable_exception._deserialize_event_json(
                    message
                )
                raise capo_bedrock_runtime.errors.service_unavailable_exception.ServiceUnavailableException(
                    data, message=data.get("message"), response=response
                )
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
        case "chunk":
            import capo_bedrock_runtime.types.bidirectional_output_payload_part

            return {
                "chunk": capo_bedrock_runtime.types.bidirectional_output_payload_part._deserialize_event_json(
                    message
                )
            }
        case str():
            return {"$unknown": {"name": event_type, "message": message}}
        case _:
            raise ValueError(
                f"InvokeModelWithBidirectionalStreamOutput: unrecognized event-type {event_type!r}"
            )
