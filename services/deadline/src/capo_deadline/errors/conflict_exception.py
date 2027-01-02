"""Generated from Smithy shape ``com.amazonaws.deadline#ConflictException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_deadline.errors import ServiceError

if TYPE_CHECKING:
    import capo_deadline.types.conflict_exception_reason
    import capo_deadline.types.exception_context
    import capo_deadline.types.string


class ConflictException_(TypedDict, closed=True):
    message: "capo_deadline.types.string.String"
    reason: "capo_deadline.types.conflict_exception_reason.ConflictExceptionReason"
    """A description of the error."""
    resource_id: "capo_deadline.types.string.String"
    """The identifier of the resource in use."""
    resource_type: "capo_deadline.types.string.String"
    """The type of the resource in use."""
    context: NotRequired["capo_deadline.types.exception_context.ExceptionContext"]
    """Information about the resources in use when the exception was thrown."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ConflictException_:
    out: ConflictException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    else:
        out["message"] = ""
    if data.get("reason") is not None:
        import capo_deadline.types.conflict_exception_reason

        out["reason"] = capo_deadline.types.conflict_exception_reason._deserialize_json(
            data["reason"]
        )
    else:
        import typing

        out["reason"] = typing.cast(
            "capo_deadline.types.conflict_exception_reason.ConflictExceptionReason", ""
        )
    if data.get("resourceId") is not None:
        out["resource_id"] = data["resourceId"]
    else:
        out["resource_id"] = ""
    if data.get("resourceType") is not None:
        out["resource_type"] = data["resourceType"]
    else:
        out["resource_type"] = ""
    if data.get("context") is not None:
        import capo_deadline.types.exception_context

        out["context"] = capo_deadline.types.exception_context._deserialize_json(
            data["context"]
        )
    return out


class ConflictException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.deadline#ConflictException``."""

    code: str | None = "ConflictException"

    def __init__(
        self,
        data: ConflictException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="ConflictException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_json(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "ConflictException":
        return cls(_deserialize_json(data), message, response=response)
