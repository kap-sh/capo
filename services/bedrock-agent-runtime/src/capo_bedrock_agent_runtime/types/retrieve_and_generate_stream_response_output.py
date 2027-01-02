"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#RetrieveAndGenerateStreamResponseOutput``."""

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
    import capo_bedrock_agent_runtime.errors.resource_not_found_exception
    import capo_bedrock_agent_runtime.errors.service_quota_exceeded_exception
    import capo_bedrock_agent_runtime.errors.throttling_exception
    import capo_bedrock_agent_runtime.errors.validation_exception
    import capo_bedrock_agent_runtime.types.citation_event
    import capo_bedrock_agent_runtime.types.guardrail_event
    import capo_bedrock_agent_runtime.types.retrieve_and_generate_output_event


class RetrieveAndGenerateStreamResponseOutputOutputMember(TypedDict, closed=True):
    output: "capo_bedrock_agent_runtime.types.retrieve_and_generate_output_event.RetrieveAndGenerateOutputEvent"


class RetrieveAndGenerateStreamResponseOutputCitationMember(TypedDict, closed=True):
    citation: "capo_bedrock_agent_runtime.types.citation_event.CitationEvent"


class RetrieveAndGenerateStreamResponseOutputGuardrailMember(TypedDict, closed=True):
    guardrail: "capo_bedrock_agent_runtime.types.guardrail_event.GuardrailEvent"


class RetrieveAndGenerateStreamResponseOutputInternalServerExceptionMember(
    TypedDict, closed=True
):
    internalServerException: "capo_bedrock_agent_runtime.errors.internal_server_exception.InternalServerException_"


class RetrieveAndGenerateStreamResponseOutputValidationExceptionMember(
    TypedDict, closed=True
):
    validationException: (
        "capo_bedrock_agent_runtime.errors.validation_exception.ValidationException_"
    )


class RetrieveAndGenerateStreamResponseOutputResourceNotFoundExceptionMember(
    TypedDict, closed=True
):
    resourceNotFoundException: "capo_bedrock_agent_runtime.errors.resource_not_found_exception.ResourceNotFoundException_"


class RetrieveAndGenerateStreamResponseOutputServiceQuotaExceededExceptionMember(
    TypedDict, closed=True
):
    serviceQuotaExceededException: "capo_bedrock_agent_runtime.errors.service_quota_exceeded_exception.ServiceQuotaExceededException_"


class RetrieveAndGenerateStreamResponseOutputThrottlingExceptionMember(
    TypedDict, closed=True
):
    throttlingException: (
        "capo_bedrock_agent_runtime.errors.throttling_exception.ThrottlingException_"
    )


class RetrieveAndGenerateStreamResponseOutputAccessDeniedExceptionMember(
    TypedDict, closed=True
):
    accessDeniedException: "capo_bedrock_agent_runtime.errors.access_denied_exception.AccessDeniedException_"


class RetrieveAndGenerateStreamResponseOutputConflictExceptionMember(
    TypedDict, closed=True
):
    conflictException: (
        "capo_bedrock_agent_runtime.errors.conflict_exception.ConflictException_"
    )


class RetrieveAndGenerateStreamResponseOutputDependencyFailedExceptionMember(
    TypedDict, closed=True
):
    dependencyFailedException: "capo_bedrock_agent_runtime.errors.dependency_failed_exception.DependencyFailedException_"


class RetrieveAndGenerateStreamResponseOutputBadGatewayExceptionMember(
    TypedDict, closed=True
):
    badGatewayException: (
        "capo_bedrock_agent_runtime.errors.bad_gateway_exception.BadGatewayException_"
    )


_RetrieveAndGenerateStreamResponseOutput: TypeAlias = (
    RetrieveAndGenerateStreamResponseOutputOutputMember
    | RetrieveAndGenerateStreamResponseOutputCitationMember
    | RetrieveAndGenerateStreamResponseOutputGuardrailMember
    | RetrieveAndGenerateStreamResponseOutputInternalServerExceptionMember
    | RetrieveAndGenerateStreamResponseOutputValidationExceptionMember
    | RetrieveAndGenerateStreamResponseOutputResourceNotFoundExceptionMember
    | RetrieveAndGenerateStreamResponseOutputServiceQuotaExceededExceptionMember
    | RetrieveAndGenerateStreamResponseOutputThrottlingExceptionMember
    | RetrieveAndGenerateStreamResponseOutputAccessDeniedExceptionMember
    | RetrieveAndGenerateStreamResponseOutputConflictExceptionMember
    | RetrieveAndGenerateStreamResponseOutputDependencyFailedExceptionMember
    | RetrieveAndGenerateStreamResponseOutputBadGatewayExceptionMember
    | UnknownEvent
)
RetrieveAndGenerateStreamResponseOutput: TypeAlias = AnyIterator[
    _RetrieveAndGenerateStreamResponseOutput
]


def _deserialize_event_json(
    message: Message, *, response: zapros.Response
) -> _RetrieveAndGenerateStreamResponseOutput:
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
        case "output":
            import capo_bedrock_agent_runtime.types.retrieve_and_generate_output_event

            return {
                "output": capo_bedrock_agent_runtime.types.retrieve_and_generate_output_event._deserialize_event_json(
                    message
                )
            }
        case "citation":
            import capo_bedrock_agent_runtime.types.citation_event

            return {
                "citation": capo_bedrock_agent_runtime.types.citation_event._deserialize_event_json(
                    message
                )
            }
        case "guardrail":
            import capo_bedrock_agent_runtime.types.guardrail_event

            return {
                "guardrail": capo_bedrock_agent_runtime.types.guardrail_event._deserialize_event_json(
                    message
                )
            }
        case str():
            return {"$unknown": {"name": event_type, "message": message}}
        case _:
            raise ValueError(
                f"RetrieveAndGenerateStreamResponseOutput: unrecognized event-type {event_type!r}"
            )
