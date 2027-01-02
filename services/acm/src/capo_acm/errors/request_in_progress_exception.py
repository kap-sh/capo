"""Generated from Smithy shape ``com.amazonaws.acm#RequestInProgressException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_acm.errors import ServiceError

if TYPE_CHECKING:
    import capo_acm.types.string


class RequestInProgressException_(TypedDict, closed=True):
    message: NotRequired["capo_acm.types.string.String"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> RequestInProgressException_:
    out: RequestInProgressException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out


class RequestInProgressException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.acm#RequestInProgressException``."""

    code: str | None = "RequestInProgressException"

    def __init__(
        self,
        data: RequestInProgressException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="RequestInProgressException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_aws_json_1_1(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "RequestInProgressException":
        return cls(_deserialize_aws_json_1_1(data), message, response=response)
