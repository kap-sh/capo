"""Generated from Smithy shape ``com.amazonaws.lambdacore#TooManyRequestsException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_lambda_core.errors import ServiceError

if TYPE_CHECKING:
    import capo_lambda_core.types.aws_gir_api_string
    import capo_lambda_core.types.throttle_reason


class TooManyRequestsException_(TypedDict, closed=True):
    retry_after_seconds: NotRequired[
        "capo_lambda_core.types.aws_gir_api_string.AwsGirApiString"
    ]
    """<p>The number of seconds to wait before retrying the request.</p>"""
    type: NotRequired["capo_lambda_core.types.aws_gir_api_string.AwsGirApiString"]
    """<p>The exception type.</p>"""
    message: NotRequired["capo_lambda_core.types.aws_gir_api_string.AwsGirApiString"]
    """<p>The error message that describes the exception.</p>"""
    reason: NotRequired["capo_lambda_core.types.throttle_reason.ThrottleReason"]
    """<p>The reason for the throttling.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: TooManyRequestsException_) -> dict:
    out: dict = {}
    if "type" in value:
        out["Type"] = value["type"]
    if "message" in value:
        out["message"] = value["message"]
    if "reason" in value:
        import capo_lambda_core.types.throttle_reason

        out["Reason"] = capo_lambda_core.types.throttle_reason.serialize_json(
            value["reason"]
        )
    return out


def deserialize_json(data: dict) -> TooManyRequestsException_:
    out: TooManyRequestsException_ = {}  # type: ignore[typeddict-item]
    if data.get("Type") is not None:
        out["type"] = data["Type"]
    if data.get("message") is not None:
        out["message"] = data["message"]
    if data.get("Reason") is not None:
        import capo_lambda_core.types.throttle_reason

        out["reason"] = capo_lambda_core.types.throttle_reason.deserialize_json(
            data["Reason"]
        )
    return out


class TooManyRequestsException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.lambdacore#TooManyRequestsException``."""

    code: str | None = "TooManyRequestsException"

    def __init__(
        self,
        data: TooManyRequestsException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="TooManyRequestsException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def from_json(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "TooManyRequestsException":
        out = deserialize_json(data)
        if "Retry-After" in response.headers:
            out["retry_after_seconds"] = response.headers["Retry-After"]
        return cls(out, message, response=response)
