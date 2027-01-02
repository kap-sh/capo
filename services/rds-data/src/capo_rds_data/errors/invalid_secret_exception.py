"""Generated from Smithy shape ``com.amazonaws.rdsdata#InvalidSecretException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_rds_data.errors import ServiceError

if TYPE_CHECKING:
    import capo_rds_data.types.error_message


class InvalidSecretException_(TypedDict, closed=True):
    message: NotRequired["capo_rds_data.types.error_message.ErrorMessage"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> InvalidSecretException_:
    out: InvalidSecretException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out


class InvalidSecretException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.rdsdata#InvalidSecretException``."""

    code: str | None = "InvalidSecretException"

    def __init__(
        self,
        data: InvalidSecretException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="InvalidSecretException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_json(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "InvalidSecretException":
        return cls(_deserialize_json(data), message, response=response)
