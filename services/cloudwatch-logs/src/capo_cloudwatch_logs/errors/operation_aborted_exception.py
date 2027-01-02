"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#OperationAbortedException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_cloudwatch_logs.errors import ServiceError

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.message


class OperationAbortedException_(TypedDict, closed=True):
    message: NotRequired["capo_cloudwatch_logs.types.message.Message"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> OperationAbortedException_:
    out: OperationAbortedException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out


class OperationAbortedException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.cloudwatchlogs#OperationAbortedException``."""

    code: str | None = "OperationAbortedException"

    def __init__(
        self,
        data: OperationAbortedException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="OperationAbortedException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_aws_json_1_1(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "OperationAbortedException":
        return cls(_deserialize_aws_json_1_1(data), message, response=response)
