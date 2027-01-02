"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#MalformedQueryException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_cloudwatch_logs.errors import ServiceError

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.message
    import capo_cloudwatch_logs.types.query_compile_error


class MalformedQueryException_(TypedDict, closed=True):
    query_compile_error: NotRequired[
        "capo_cloudwatch_logs.types.query_compile_error.QueryCompileError"
    ]
    message: NotRequired["capo_cloudwatch_logs.types.message.Message"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> MalformedQueryException_:
    out: MalformedQueryException_ = {}  # type: ignore[typeddict-item]
    if data.get("queryCompileError") is not None:
        import capo_cloudwatch_logs.types.query_compile_error

        out["query_compile_error"] = (
            capo_cloudwatch_logs.types.query_compile_error._deserialize_aws_json_1_1(
                data["queryCompileError"]
            )
        )
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out


class MalformedQueryException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.cloudwatchlogs#MalformedQueryException``."""

    code: str | None = "MalformedQueryException"

    def __init__(
        self,
        data: MalformedQueryException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="MalformedQueryException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_aws_json_1_1(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "MalformedQueryException":
        return cls(_deserialize_aws_json_1_1(data), message, response=response)
