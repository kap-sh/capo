"""Generated from Smithy shape ``com.amazonaws.kms#DependencyTimeoutException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_kms.errors import ServiceError

if TYPE_CHECKING:
    import capo_kms.types.error_message_type


class DependencyTimeoutException_(TypedDict, closed=True):
    message: NotRequired["capo_kms.types.error_message_type.ErrorMessageType"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DependencyTimeoutException_:
    out: DependencyTimeoutException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out


class DependencyTimeoutException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.kms#DependencyTimeoutException``."""

    code: str | None = "DependencyTimeoutException"

    def __init__(
        self,
        data: DependencyTimeoutException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "server",
            is_throttling_error=False,
            is_retryable=False,
            code="DependencyTimeoutException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_aws_json_1_1(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "DependencyTimeoutException":
        return cls(_deserialize_aws_json_1_1(data), message, response=response)
