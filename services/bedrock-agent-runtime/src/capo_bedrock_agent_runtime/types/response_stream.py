"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#ResponseStream``."""

from typing import TYPE_CHECKING, TypeAlias

import zapros
from typing_extensions import TypedDict

from capo_bedrock_agent_runtime._iter import AnyIterator
from capo_bedrock_agent_runtime._protocol.eventstream import Message
from capo_bedrock_agent_runtime.errors import (
    UnknownServiceError,
)
from capo_bedrock_agent_runtime.types._unknown import UnknownEvent

if TYPE_CHECKING:
    import capo_bedrock_agent_runtime.errors.access_denied_exception
    import capo_bedrock_agent_runtime.errors.bad_gateway_exception
    import capo_bedrock_agent_runtime.errors.conflict_exception
    import capo_bedrock_agent_runtime.errors.dependency_failed_exception
    import capo_bedrock_agent_runtime.errors.internal_server_exception
    import capo_bedrock_agent_runtime.errors.model_not_ready_exception
    import capo_bedrock_agent_runtime.errors.resource_not_found_exception
    import capo_bedrock_agent_runtime.errors.service_quota_exceeded_exception
    import capo_bedrock_agent_runtime.errors.throttling_exception
    import capo_bedrock_agent_runtime.errors.validation_exception
    import capo_bedrock_agent_runtime.types.file_part
    import capo_bedrock_agent_runtime.types.payload_part
    import capo_bedrock_agent_runtime.types.return_control_payload
    import capo_bedrock_agent_runtime.types.trace_part


class ResponseStreamChunkMember(TypedDict, closed=True):
    chunk: "capo_bedrock_agent_runtime.types.payload_part.PayloadPart"


class ResponseStreamTraceMember(TypedDict, closed=True):
    trace: "capo_bedrock_agent_runtime.types.trace_part.TracePart"


class ResponseStreamReturnControlMember(TypedDict, closed=True):
    returnControl: (
        "capo_bedrock_agent_runtime.types.return_control_payload.ReturnControlPayload"
    )


class ResponseStreamInternalServerExceptionMember(TypedDict, closed=True):
    internalServerException: "capo_bedrock_agent_runtime.errors.internal_server_exception.InternalServerException_"


class ResponseStreamValidationExceptionMember(TypedDict, closed=True):
    validationException: (
        "capo_bedrock_agent_runtime.errors.validation_exception.ValidationException_"
    )


class ResponseStreamResourceNotFoundExceptionMember(TypedDict, closed=True):
    resourceNotFoundException: "capo_bedrock_agent_runtime.errors.resource_not_found_exception.ResourceNotFoundException_"


class ResponseStreamServiceQuotaExceededExceptionMember(TypedDict, closed=True):
    serviceQuotaExceededException: "capo_bedrock_agent_runtime.errors.service_quota_exceeded_exception.ServiceQuotaExceededException_"


class ResponseStreamThrottlingExceptionMember(TypedDict, closed=True):
    throttlingException: (
        "capo_bedrock_agent_runtime.errors.throttling_exception.ThrottlingException_"
    )


class ResponseStreamAccessDeniedExceptionMember(TypedDict, closed=True):
    accessDeniedException: "capo_bedrock_agent_runtime.errors.access_denied_exception.AccessDeniedException_"


class ResponseStreamConflictExceptionMember(TypedDict, closed=True):
    conflictException: (
        "capo_bedrock_agent_runtime.errors.conflict_exception.ConflictException_"
    )


class ResponseStreamDependencyFailedExceptionMember(TypedDict, closed=True):
    dependencyFailedException: "capo_bedrock_agent_runtime.errors.dependency_failed_exception.DependencyFailedException_"


class ResponseStreamBadGatewayExceptionMember(TypedDict, closed=True):
    badGatewayException: (
        "capo_bedrock_agent_runtime.errors.bad_gateway_exception.BadGatewayException_"
    )


class ResponseStreamModelNotReadyExceptionMember(TypedDict, closed=True):
    modelNotReadyException: "capo_bedrock_agent_runtime.errors.model_not_ready_exception.ModelNotReadyException_"


class ResponseStreamFilesMember(TypedDict, closed=True):
    files: "capo_bedrock_agent_runtime.types.file_part.FilePart"


_ResponseStream: TypeAlias = (
    ResponseStreamChunkMember
    | ResponseStreamTraceMember
    | ResponseStreamReturnControlMember
    | ResponseStreamInternalServerExceptionMember
    | ResponseStreamValidationExceptionMember
    | ResponseStreamResourceNotFoundExceptionMember
    | ResponseStreamServiceQuotaExceededExceptionMember
    | ResponseStreamThrottlingExceptionMember
    | ResponseStreamAccessDeniedExceptionMember
    | ResponseStreamConflictExceptionMember
    | ResponseStreamDependencyFailedExceptionMember
    | ResponseStreamBadGatewayExceptionMember
    | ResponseStreamModelNotReadyExceptionMember
    | ResponseStreamFilesMember
    | UnknownEvent
)
ResponseStream: TypeAlias = AnyIterator[_ResponseStream]


def _deserialize_event_json(
    message: Message, *, response: zapros.Response
) -> _ResponseStream:
    headers = message.headers
    message_type = headers.get(":message-type", "event")
    if message_type == "exception":
        exception_type = headers.get(":exception-type")
        match exception_type:
            case "internalServerException":
                import capo_bedrock_agent_runtime.errors.internal_server_exception

                data = capo_bedrock_agent_runtime.errors.internal_server_exception._deserialize_event_json(
                    message
                )
                raise capo_bedrock_agent_runtime.errors.internal_server_exception.InternalServerException(
                    data, message=data.get("message"), response=response
                )
            case "validationException":
                import capo_bedrock_agent_runtime.errors.validation_exception

                data = capo_bedrock_agent_runtime.errors.validation_exception._deserialize_event_json(
                    message
                )
                raise capo_bedrock_agent_runtime.errors.validation_exception.ValidationException(
                    data, message=data.get("message"), response=response
                )
            case "resourceNotFoundException":
                import capo_bedrock_agent_runtime.errors.resource_not_found_exception

                data = capo_bedrock_agent_runtime.errors.resource_not_found_exception._deserialize_event_json(
                    message
                )
                raise capo_bedrock_agent_runtime.errors.resource_not_found_exception.ResourceNotFoundException(
                    data, message=data.get("message"), response=response
                )
            case "serviceQuotaExceededException":
                import capo_bedrock_agent_runtime.errors.service_quota_exceeded_exception

                data = capo_bedrock_agent_runtime.errors.service_quota_exceeded_exception._deserialize_event_json(
                    message
                )
                raise capo_bedrock_agent_runtime.errors.service_quota_exceeded_exception.ServiceQuotaExceededException(
                    data, message=data.get("message"), response=response
                )
            case "throttlingException":
                import capo_bedrock_agent_runtime.errors.throttling_exception

                data = capo_bedrock_agent_runtime.errors.throttling_exception._deserialize_event_json(
                    message
                )
                raise capo_bedrock_agent_runtime.errors.throttling_exception.ThrottlingException(
                    data, message=data.get("message"), response=response
                )
            case "accessDeniedException":
                import capo_bedrock_agent_runtime.errors.access_denied_exception

                data = capo_bedrock_agent_runtime.errors.access_denied_exception._deserialize_event_json(
                    message
                )
                raise capo_bedrock_agent_runtime.errors.access_denied_exception.AccessDeniedException(
                    data, message=data.get("message"), response=response
                )
            case "conflictException":
                import capo_bedrock_agent_runtime.errors.conflict_exception

                data = capo_bedrock_agent_runtime.errors.conflict_exception._deserialize_event_json(
                    message
                )
                raise capo_bedrock_agent_runtime.errors.conflict_exception.ConflictException(
                    data, message=data.get("message"), response=response
                )
            case "dependencyFailedException":
                import capo_bedrock_agent_runtime.errors.dependency_failed_exception

                data = capo_bedrock_agent_runtime.errors.dependency_failed_exception._deserialize_event_json(
                    message
                )
                raise capo_bedrock_agent_runtime.errors.dependency_failed_exception.DependencyFailedException(
                    data, message=data.get("message"), response=response
                )
            case "badGatewayException":
                import capo_bedrock_agent_runtime.errors.bad_gateway_exception

                data = capo_bedrock_agent_runtime.errors.bad_gateway_exception._deserialize_event_json(
                    message
                )
                raise capo_bedrock_agent_runtime.errors.bad_gateway_exception.BadGatewayException(
                    data, message=data.get("message"), response=response
                )
            case "modelNotReadyException":
                import capo_bedrock_agent_runtime.errors.model_not_ready_exception

                data = capo_bedrock_agent_runtime.errors.model_not_ready_exception._deserialize_event_json(
                    message
                )
                raise capo_bedrock_agent_runtime.errors.model_not_ready_exception.ModelNotReadyException(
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
            import capo_bedrock_agent_runtime.types.payload_part

            return {
                "chunk": capo_bedrock_agent_runtime.types.payload_part._deserialize_event_json(
                    message
                )
            }
        case "trace":
            import capo_bedrock_agent_runtime.types.trace_part

            return {
                "trace": capo_bedrock_agent_runtime.types.trace_part._deserialize_event_json(
                    message
                )
            }
        case "returnControl":
            import capo_bedrock_agent_runtime.types.return_control_payload

            return {
                "returnControl": capo_bedrock_agent_runtime.types.return_control_payload._deserialize_event_json(
                    message
                )
            }
        case "files":
            import capo_bedrock_agent_runtime.types.file_part

            return {
                "files": capo_bedrock_agent_runtime.types.file_part._deserialize_event_json(
                    message
                )
            }
        case str():
            return {"$unknown": {"name": event_type, "message": message}}
        case _:
            raise ValueError(f"ResponseStream: unrecognized event-type {event_type!r}")
