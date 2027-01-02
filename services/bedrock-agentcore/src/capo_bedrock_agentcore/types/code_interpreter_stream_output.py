"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#CodeInterpreterStreamOutput``."""

from typing import TYPE_CHECKING, TypeAlias

import zapros
from typing_extensions import TypedDict

from capo_bedrock_agentcore._iter import AnyIterator
from capo_bedrock_agentcore._protocol.eventstream import Message
from capo_bedrock_agentcore.errors import (
    UnknownServiceError,
)
from capo_bedrock_agentcore.types._unknown import UnknownEvent

if TYPE_CHECKING:
    import capo_bedrock_agentcore.errors.access_denied_exception
    import capo_bedrock_agentcore.errors.conflict_exception
    import capo_bedrock_agentcore.errors.internal_server_exception
    import capo_bedrock_agentcore.errors.resource_not_found_exception
    import capo_bedrock_agentcore.errors.service_quota_exceeded_exception
    import capo_bedrock_agentcore.errors.throttling_exception
    import capo_bedrock_agentcore.errors.validation_exception
    import capo_bedrock_agentcore.types.code_interpreter_result


class CodeInterpreterStreamOutputResultMember(TypedDict, closed=True):
    result: "capo_bedrock_agentcore.types.code_interpreter_result.CodeInterpreterResult"


class CodeInterpreterStreamOutputAccessDeniedExceptionMember(TypedDict, closed=True):
    accessDeniedException: (
        "capo_bedrock_agentcore.errors.access_denied_exception.AccessDeniedException_"
    )


class CodeInterpreterStreamOutputConflictExceptionMember(TypedDict, closed=True):
    conflictException: (
        "capo_bedrock_agentcore.errors.conflict_exception.ConflictException_"
    )


class CodeInterpreterStreamOutputInternalServerExceptionMember(TypedDict, closed=True):
    internalServerException: "capo_bedrock_agentcore.errors.internal_server_exception.InternalServerException_"


class CodeInterpreterStreamOutputResourceNotFoundExceptionMember(
    TypedDict, closed=True
):
    resourceNotFoundException: "capo_bedrock_agentcore.errors.resource_not_found_exception.ResourceNotFoundException_"


class CodeInterpreterStreamOutputServiceQuotaExceededExceptionMember(
    TypedDict, closed=True
):
    serviceQuotaExceededException: "capo_bedrock_agentcore.errors.service_quota_exceeded_exception.ServiceQuotaExceededException_"


class CodeInterpreterStreamOutputThrottlingExceptionMember(TypedDict, closed=True):
    throttlingException: (
        "capo_bedrock_agentcore.errors.throttling_exception.ThrottlingException_"
    )


class CodeInterpreterStreamOutputValidationExceptionMember(TypedDict, closed=True):
    validationException: (
        "capo_bedrock_agentcore.errors.validation_exception.ValidationException_"
    )


_CodeInterpreterStreamOutput: TypeAlias = (
    CodeInterpreterStreamOutputResultMember
    | CodeInterpreterStreamOutputAccessDeniedExceptionMember
    | CodeInterpreterStreamOutputConflictExceptionMember
    | CodeInterpreterStreamOutputInternalServerExceptionMember
    | CodeInterpreterStreamOutputResourceNotFoundExceptionMember
    | CodeInterpreterStreamOutputServiceQuotaExceededExceptionMember
    | CodeInterpreterStreamOutputThrottlingExceptionMember
    | CodeInterpreterStreamOutputValidationExceptionMember
    | UnknownEvent
)
CodeInterpreterStreamOutput: TypeAlias = AnyIterator[_CodeInterpreterStreamOutput]


def _deserialize_event_json(
    message: Message, *, response: zapros.Response
) -> _CodeInterpreterStreamOutput:
    headers = message.headers
    message_type = headers.get(":message-type", "event")
    if message_type == "exception":
        exception_type = headers.get(":exception-type")
        match exception_type:
            case "accessDeniedException":
                import capo_bedrock_agentcore.errors.access_denied_exception

                data = capo_bedrock_agentcore.errors.access_denied_exception._deserialize_event_json(
                    message
                )
                raise capo_bedrock_agentcore.errors.access_denied_exception.AccessDeniedException(
                    data, message=data.get("message"), response=response
                )
            case "conflictException":
                import capo_bedrock_agentcore.errors.conflict_exception

                data = capo_bedrock_agentcore.errors.conflict_exception._deserialize_event_json(
                    message
                )
                raise capo_bedrock_agentcore.errors.conflict_exception.ConflictException(
                    data, message=data.get("message"), response=response
                )
            case "internalServerException":
                import capo_bedrock_agentcore.errors.internal_server_exception

                data = capo_bedrock_agentcore.errors.internal_server_exception._deserialize_event_json(
                    message
                )
                raise capo_bedrock_agentcore.errors.internal_server_exception.InternalServerException(
                    data, message=data.get("message"), response=response
                )
            case "resourceNotFoundException":
                import capo_bedrock_agentcore.errors.resource_not_found_exception

                data = capo_bedrock_agentcore.errors.resource_not_found_exception._deserialize_event_json(
                    message
                )
                raise capo_bedrock_agentcore.errors.resource_not_found_exception.ResourceNotFoundException(
                    data, message=data.get("message"), response=response
                )
            case "serviceQuotaExceededException":
                import capo_bedrock_agentcore.errors.service_quota_exceeded_exception

                data = capo_bedrock_agentcore.errors.service_quota_exceeded_exception._deserialize_event_json(
                    message
                )
                raise capo_bedrock_agentcore.errors.service_quota_exceeded_exception.ServiceQuotaExceededException(
                    data, message=data.get("message"), response=response
                )
            case "throttlingException":
                import capo_bedrock_agentcore.errors.throttling_exception

                data = capo_bedrock_agentcore.errors.throttling_exception._deserialize_event_json(
                    message
                )
                raise capo_bedrock_agentcore.errors.throttling_exception.ThrottlingException(
                    data, message=data.get("message"), response=response
                )
            case "validationException":
                import capo_bedrock_agentcore.errors.validation_exception

                data = capo_bedrock_agentcore.errors.validation_exception._deserialize_event_json(
                    message
                )
                raise capo_bedrock_agentcore.errors.validation_exception.ValidationException(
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
        case "result":
            import capo_bedrock_agentcore.types.code_interpreter_result

            return {
                "result": capo_bedrock_agentcore.types.code_interpreter_result._deserialize_event_json(
                    message
                )
            }
        case str():
            return {"$unknown": {"name": event_type, "message": message}}
        case _:
            raise ValueError(
                f"CodeInterpreterStreamOutput: unrecognized event-type {event_type!r}"
            )
