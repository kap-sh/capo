"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#SessionStreamingException``."""

import json
from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_cloudwatch_logs._protocol.eventstream import Message
from capo_cloudwatch_logs.errors import ServiceError

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.message


class SessionStreamingException_(TypedDict, closed=True):
    message: NotRequired["capo_cloudwatch_logs.types.message.Message"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> SessionStreamingException_:
    out: SessionStreamingException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out


class SessionStreamingException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.cloudwatchlogs#SessionStreamingException``."""

    code: str | None = "SessionStreamingException"

    def __init__(
        self,
        data: SessionStreamingException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="SessionStreamingException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_aws_json_1_1(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "SessionStreamingException":
        return cls(_deserialize_aws_json_1_1(data), message, response=response)


def _deserialize_event_aws_json_1_1(message: Message) -> SessionStreamingException_:
    headers = message.headers  # noqa: F841
    payload = message.payload  # noqa: F841
    out: SessionStreamingException_ = {}  # type: ignore[typeddict-item]
    if payload:
        out = _deserialize_aws_json_1_1(json.loads(payload))
    return out
