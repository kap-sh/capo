"""Generated from Smithy shape ``com.amazonaws.lambda#CapacityProviderLimitExceededException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_lambda.errors import ServiceError

if TYPE_CHECKING:
    import capo_lambda.types.string


class CapacityProviderLimitExceededException_(TypedDict, closed=True):
    type: NotRequired["capo_lambda.types.string.String"]
    """<p>The exception type.</p>"""
    message: NotRequired["capo_lambda.types.string.String"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CapacityProviderLimitExceededException_:
    out: CapacityProviderLimitExceededException_ = {}  # type: ignore[typeddict-item]
    if data.get("Type") is not None:
        out["type"] = data["Type"]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out


class CapacityProviderLimitExceededException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.lambda#CapacityProviderLimitExceededException``."""

    code: str | None = "CapacityProviderLimitExceededException"

    def __init__(
        self,
        data: CapacityProviderLimitExceededException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="CapacityProviderLimitExceededException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_json(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "CapacityProviderLimitExceededException":
        return cls(_deserialize_json(data), message, response=response)
