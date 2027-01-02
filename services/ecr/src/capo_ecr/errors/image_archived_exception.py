"""Generated from Smithy shape ``com.amazonaws.ecr#ImageArchivedException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_ecr.errors import ServiceError

if TYPE_CHECKING:
    import capo_ecr.types.exception_message


class ImageArchivedException_(TypedDict, closed=True):
    message: NotRequired["capo_ecr.types.exception_message.ExceptionMessage"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ImageArchivedException_:
    out: ImageArchivedException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out


class ImageArchivedException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.ecr#ImageArchivedException``."""

    code: str | None = "ImageArchivedException"

    def __init__(
        self,
        data: ImageArchivedException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="ImageArchivedException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_aws_json_1_1(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "ImageArchivedException":
        return cls(_deserialize_aws_json_1_1(data), message, response=response)
