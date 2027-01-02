"""Generated from Smithy shape ``com.amazonaws.partnercentralanalytics#IdempotentParameterMismatchException``."""

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_partnercentral_analytics.errors import ServiceError


class IdempotentParameterMismatchException_(TypedDict, closed=True):
    message: NotRequired["str"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> IdempotentParameterMismatchException_:
    out: IdempotentParameterMismatchException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out


class IdempotentParameterMismatchException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.partnercentralanalytics#IdempotentParameterMismatchException``."""

    code: str | None = "IdempotentParameterMismatchException"

    def __init__(
        self,
        data: IdempotentParameterMismatchException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="IdempotentParameterMismatchException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_json(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "IdempotentParameterMismatchException":
        return cls(_deserialize_json(data), message, response=response)
