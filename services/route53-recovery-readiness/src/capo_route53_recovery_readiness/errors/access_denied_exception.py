"""Generated from Smithy shape ``com.amazonaws.route53recoveryreadiness#AccessDeniedException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_route53_recovery_readiness.errors import ServiceError

if TYPE_CHECKING:
    import capo_route53_recovery_readiness.types.__string


class AccessDeniedException_(TypedDict, closed=True):
    message: NotRequired["capo_route53_recovery_readiness.types.__string.__string"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AccessDeniedException_:
    out: AccessDeniedException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out


class AccessDeniedException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.route53recoveryreadiness#AccessDeniedException``."""

    code: str | None = "AccessDeniedException"

    def __init__(
        self,
        data: AccessDeniedException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="AccessDeniedException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_json(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "AccessDeniedException":
        return cls(_deserialize_json(data), message, response=response)
