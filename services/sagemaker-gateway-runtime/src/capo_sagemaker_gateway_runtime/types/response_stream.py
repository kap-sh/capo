"""Generated from Smithy shape ``com.amazonaws.sagemakergatewayruntime#ResponseStream``."""

from typing import TYPE_CHECKING, TypeAlias

import zapros
from typing_extensions import TypedDict

from capo_sagemaker_gateway_runtime._iter import AnyIterator
from capo_sagemaker_gateway_runtime._protocol.eventstream import Message
from capo_sagemaker_gateway_runtime.errors import (
    UnknownServiceError,
)
from capo_sagemaker_gateway_runtime.types._unknown import UnknownEvent

if TYPE_CHECKING:
    import capo_sagemaker_gateway_runtime.errors.internal_stream_failure
    import capo_sagemaker_gateway_runtime.errors.model_stream_error
    import capo_sagemaker_gateway_runtime.types.payload_part


class ResponseStreamPayloadPartMember(TypedDict, closed=True):
    PayloadPart: "capo_sagemaker_gateway_runtime.types.payload_part.PayloadPart"


class ResponseStreamModelStreamErrorMember(TypedDict, closed=True):
    ModelStreamError: (
        "capo_sagemaker_gateway_runtime.errors.model_stream_error.ModelStreamError_"
    )


class ResponseStreamInternalStreamFailureMember(TypedDict, closed=True):
    InternalStreamFailure: "capo_sagemaker_gateway_runtime.errors.internal_stream_failure.InternalStreamFailure_"


_ResponseStream: TypeAlias = (
    ResponseStreamPayloadPartMember
    | ResponseStreamModelStreamErrorMember
    | ResponseStreamInternalStreamFailureMember
    | UnknownEvent
)
ResponseStream: TypeAlias = AnyIterator[_ResponseStream]


def serialize_event_json(value: _ResponseStream) -> bytes:
    match value:
        case {"$unknown": {"name": name}}:
            raise ValueError(f"ResponseStream: cannot serialize unknown event {name!r}")
        case {"PayloadPart": payload}:
            import capo_sagemaker_gateway_runtime.types.payload_part

            return (
                capo_sagemaker_gateway_runtime.types.payload_part.serialize_event_json(
                    payload
                )
            )
        case {"ModelStreamError": payload}:
            import capo_sagemaker_gateway_runtime.errors.model_stream_error

            return capo_sagemaker_gateway_runtime.errors.model_stream_error.serialize_event_json(
                payload
            )
        case {"InternalStreamFailure": payload}:
            import capo_sagemaker_gateway_runtime.errors.internal_stream_failure

            return capo_sagemaker_gateway_runtime.errors.internal_stream_failure.serialize_event_json(
                payload
            )
        case _:
            raise ValueError(f"ResponseStream: unrecognized variant {value!r}")


def deserialize_event_json(
    message: Message, *, response: zapros.Response
) -> _ResponseStream:
    headers = message.headers
    message_type = headers.get(":message-type", "event")
    if message_type == "exception":
        exception_type = headers.get(":exception-type")
        match exception_type:
            case "ModelStreamError":
                import capo_sagemaker_gateway_runtime.errors.model_stream_error

                data = capo_sagemaker_gateway_runtime.errors.model_stream_error.deserialize_event_json(
                    message
                )
                raise capo_sagemaker_gateway_runtime.errors.model_stream_error.ModelStreamError(
                    data, message=data.get("message"), response=response
                )
            case "InternalStreamFailure":
                import capo_sagemaker_gateway_runtime.errors.internal_stream_failure

                data = capo_sagemaker_gateway_runtime.errors.internal_stream_failure.deserialize_event_json(
                    message
                )
                raise capo_sagemaker_gateway_runtime.errors.internal_stream_failure.InternalStreamFailure(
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
        case "PayloadPart":
            import capo_sagemaker_gateway_runtime.types.payload_part

            return {
                "PayloadPart": capo_sagemaker_gateway_runtime.types.payload_part.deserialize_event_json(
                    message
                )
            }
        case str():
            return {"$unknown": {"name": event_type, "message": message}}
        case _:
            raise ValueError(f"ResponseStream: unrecognized event-type {event_type!r}")
