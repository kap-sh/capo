"""Generated from Smithy shape ``com.amazonaws.ssm#MaxDocumentSizeExceeded``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_ssm.errors import ServiceError

if TYPE_CHECKING:
    import capo_ssm.types.string


class MaxDocumentSizeExceeded_(TypedDict, closed=True):
    message: NotRequired["capo_ssm.types.string.String"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> MaxDocumentSizeExceeded_:
    out: MaxDocumentSizeExceeded_ = {}  # type: ignore[typeddict-item]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    return out


class MaxDocumentSizeExceeded(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.ssm#MaxDocumentSizeExceeded``."""

    code: str | None = "MaxDocumentSizeExceeded"

    def __init__(
        self,
        data: MaxDocumentSizeExceeded_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="MaxDocumentSizeExceeded",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_aws_json_1_1(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "MaxDocumentSizeExceeded":
        return cls(_deserialize_aws_json_1_1(data), message, response=response)
