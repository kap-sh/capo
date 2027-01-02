"""Generated from Smithy shape ``com.amazonaws.ecr#UnsupportedImageTypeException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_ecr.errors import ServiceError

if TYPE_CHECKING:
    import capo_ecr.types.exception_message


class UnsupportedImageTypeException_(TypedDict, closed=True):
    message: NotRequired["capo_ecr.types.exception_message.ExceptionMessage"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UnsupportedImageTypeException_:
    out: UnsupportedImageTypeException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out


class UnsupportedImageTypeException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.ecr#UnsupportedImageTypeException``."""

    code: str | None = "UnsupportedImageTypeException"

    def __init__(
        self,
        data: UnsupportedImageTypeException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="UnsupportedImageTypeException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_aws_json_1_1(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "UnsupportedImageTypeException":
        return cls(_deserialize_aws_json_1_1(data), message, response=response)
