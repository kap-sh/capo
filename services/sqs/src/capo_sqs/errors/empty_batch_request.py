"""Generated from Smithy shape ``com.amazonaws.sqs#EmptyBatchRequest``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_sqs.errors import ServiceError

if TYPE_CHECKING:
    import capo_sqs.types.exception_message


class EmptyBatchRequest_(TypedDict, closed=True):
    message: NotRequired["capo_sqs.types.exception_message.ExceptionMessage"]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> EmptyBatchRequest_:
    out: EmptyBatchRequest_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out


class EmptyBatchRequest(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.sqs#EmptyBatchRequest``."""

    code: str | None = "EmptyBatchRequest"

    def __init__(
        self,
        data: EmptyBatchRequest_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="EmptyBatchRequest",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_aws_json_1_0(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "EmptyBatchRequest":
        return cls(_deserialize_aws_json_1_0(data), message, response=response)
