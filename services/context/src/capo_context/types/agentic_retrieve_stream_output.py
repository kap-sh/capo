"""Generated from Smithy shape ``com.amazonaws.context#AgenticRetrieveStreamOutput``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_context._iter import AnyIterator
from capo_context.types._unknown import UnknownEvent

if TYPE_CHECKING:
    import capo_context.errors.access_denied_exception
    import capo_context.errors.internal_server_exception
    import capo_context.errors.resource_not_found_exception
    import capo_context.types.agentic_retrieve_response_event
    import capo_context.types.agentic_retrieve_result_event
    import capo_context.types.agentic_retrieve_trace_event


class AgenticRetrieveStreamOutputTraceEventMember(TypedDict, closed=True):
    traceEvent: (
        "capo_context.types.agentic_retrieve_trace_event.AgenticRetrieveTraceEvent"
    )


class AgenticRetrieveStreamOutputResponseEventMember(TypedDict, closed=True):
    responseEvent: "capo_context.types.agentic_retrieve_response_event.AgenticRetrieveResponseEvent"


class AgenticRetrieveStreamOutputResultMember(TypedDict, closed=True):
    result: (
        "capo_context.types.agentic_retrieve_result_event.AgenticRetrieveResultEvent"
    )


class AgenticRetrieveStreamOutputAccessDeniedExceptionMember(TypedDict, closed=True):
    accessDeniedException: (
        "capo_context.errors.access_denied_exception.AccessDeniedException_"
    )


class AgenticRetrieveStreamOutputResourceNotFoundExceptionMember(
    TypedDict, closed=True
):
    resourceNotFoundException: (
        "capo_context.errors.resource_not_found_exception.ResourceNotFoundException_"
    )


class AgenticRetrieveStreamOutputInternalServerExceptionMember(TypedDict, closed=True):
    internalServerException: (
        "capo_context.errors.internal_server_exception.InternalServerException_"
    )


_AgenticRetrieveStreamOutput: TypeAlias = (
    AgenticRetrieveStreamOutputTraceEventMember
    | AgenticRetrieveStreamOutputResponseEventMember
    | AgenticRetrieveStreamOutputResultMember
    | AgenticRetrieveStreamOutputAccessDeniedExceptionMember
    | AgenticRetrieveStreamOutputResourceNotFoundExceptionMember
    | AgenticRetrieveStreamOutputInternalServerExceptionMember
    | UnknownEvent
)
AgenticRetrieveStreamOutput: TypeAlias = AnyIterator[_AgenticRetrieveStreamOutput]
