"""Generated from Smithy shape ``com.amazonaws.sqs#QueueNameExists``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_sqs.errors import ServiceError

if TYPE_CHECKING:
    import capo_sqs.types.exception_message


class QueueNameExists_(TypedDict, closed=True):
    message: NotRequired["capo_sqs.types.exception_message.ExceptionMessage"]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> QueueNameExists_:
    out: QueueNameExists_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out


class QueueNameExists(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.sqs#QueueNameExists``."""

    code: str | None = "QueueNameExists"

    def __init__(
        self,
        data: QueueNameExists_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="QueueNameExists",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_aws_json_1_0(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "QueueNameExists":
        return cls(_deserialize_aws_json_1_0(data), message, response=response)
