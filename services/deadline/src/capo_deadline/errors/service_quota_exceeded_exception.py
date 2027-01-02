"""Generated from Smithy shape ``com.amazonaws.deadline#ServiceQuotaExceededException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_deadline.errors import ServiceError

if TYPE_CHECKING:
    import capo_deadline.types.exception_context
    import capo_deadline.types.service_quota_exceeded_exception_reason
    import capo_deadline.types.string


class ServiceQuotaExceededException_(TypedDict, closed=True):
    message: "capo_deadline.types.string.String"
    reason: "capo_deadline.types.service_quota_exceeded_exception_reason.ServiceQuotaExceededExceptionReason"
    """A string that describes the reason the quota was exceeded."""
    resource_type: "capo_deadline.types.string.String"
    """The type of the affected resource"""
    service_code: "capo_deadline.types.string.String"
    """Identifies the service that exceeded the quota."""
    quota_code: "capo_deadline.types.string.String"
    """Identifies the quota that has been exceeded."""
    resource_id: NotRequired["capo_deadline.types.string.String"]
    """The identifier of the affected resource."""
    context: NotRequired["capo_deadline.types.exception_context.ExceptionContext"]
    """Information about the resources in use when the exception was thrown."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ServiceQuotaExceededException_:
    out: ServiceQuotaExceededException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    else:
        out["message"] = ""
    if data.get("reason") is not None:
        import capo_deadline.types.service_quota_exceeded_exception_reason

        out["reason"] = (
            capo_deadline.types.service_quota_exceeded_exception_reason._deserialize_json(
                data["reason"]
            )
        )
    else:
        import typing

        out["reason"] = typing.cast(
            "capo_deadline.types.service_quota_exceeded_exception_reason.ServiceQuotaExceededExceptionReason",
            "",
        )
    if data.get("resourceType") is not None:
        out["resource_type"] = data["resourceType"]
    else:
        out["resource_type"] = ""
    if data.get("serviceCode") is not None:
        out["service_code"] = data["serviceCode"]
    else:
        out["service_code"] = ""
    if data.get("quotaCode") is not None:
        out["quota_code"] = data["quotaCode"]
    else:
        out["quota_code"] = ""
    if data.get("resourceId") is not None:
        out["resource_id"] = data["resourceId"]
    if data.get("context") is not None:
        import capo_deadline.types.exception_context

        out["context"] = capo_deadline.types.exception_context._deserialize_json(
            data["context"]
        )
    return out


class ServiceQuotaExceededException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.deadline#ServiceQuotaExceededException``."""

    code: str | None = "ServiceQuotaExceededException"

    def __init__(
        self,
        data: ServiceQuotaExceededException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="ServiceQuotaExceededException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_json(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "ServiceQuotaExceededException":
        return cls(_deserialize_json(data), message, response=response)
