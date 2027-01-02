"""Generated from Smithy shape ``com.amazonaws.lambdacore#InvalidParameterValueException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_lambda_core.errors import ServiceError

if TYPE_CHECKING:
    import capo_lambda_core.types.aws_gir_api_string


class InvalidParameterValueException_(TypedDict, closed=True):
    type: NotRequired["capo_lambda_core.types.aws_gir_api_string.AwsGirApiString"]
    """<p>The exception type.</p>"""
    message: NotRequired["capo_lambda_core.types.aws_gir_api_string.AwsGirApiString"]
    """<p>The error message that describes the exception.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> InvalidParameterValueException_:
    out: InvalidParameterValueException_ = {}  # type: ignore[typeddict-item]
    if data.get("Type") is not None:
        out["type"] = data["Type"]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out


class InvalidParameterValueException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.lambdacore#InvalidParameterValueException``."""

    code: str | None = "InvalidParameterValueException"

    def __init__(
        self,
        data: InvalidParameterValueException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="InvalidParameterValueException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_json(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "InvalidParameterValueException":
        return cls(_deserialize_json(data), message, response=response)
