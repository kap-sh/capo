"""Generated from Smithy shape ``com.amazonaws.cloudwatchevents#InvalidEventPatternException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_cloudwatch_events.errors import ServiceError

if TYPE_CHECKING:
    import capo_cloudwatch_events.types.error_message


class InvalidEventPatternException_(TypedDict, closed=True):
    message: NotRequired["capo_cloudwatch_events.types.error_message.ErrorMessage"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> InvalidEventPatternException_:
    out: InvalidEventPatternException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out


class InvalidEventPatternException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.cloudwatchevents#InvalidEventPatternException``."""

    code: str | None = "InvalidEventPatternException"

    def __init__(
        self,
        data: InvalidEventPatternException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="InvalidEventPatternException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_aws_json_1_1(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "InvalidEventPatternException":
        return cls(_deserialize_aws_json_1_1(data), message, response=response)
