"""Generated from Smithy shape ``com.amazonaws.appsync#ApiLimitExceededException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_appsync.errors import ServiceError

if TYPE_CHECKING:
    import capo_appsync.types.string


class ApiLimitExceededException_(TypedDict, closed=True):
    message: NotRequired["capo_appsync.types.string.String"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ApiLimitExceededException_:
    out: ApiLimitExceededException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out


class ApiLimitExceededException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.appsync#ApiLimitExceededException``."""

    code: str | None = "ApiLimitExceededException"

    def __init__(
        self,
        data: ApiLimitExceededException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="ApiLimitExceededException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_json(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "ApiLimitExceededException":
        return cls(_deserialize_json(data), message, response=response)
