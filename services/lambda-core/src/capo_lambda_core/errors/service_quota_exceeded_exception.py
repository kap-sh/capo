"""Generated from Smithy shape ``com.amazonaws.lambdacore#ServiceQuotaExceededException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_lambda_core.errors import ServiceError

if TYPE_CHECKING:
    import capo_lambda_core.types.aws_gir_api_string


class ServiceQuotaExceededException_(TypedDict, closed=True):
    type: NotRequired["capo_lambda_core.types.aws_gir_api_string.AwsGirApiString"]
    """<p>The exception type.</p>"""
    message: NotRequired["capo_lambda_core.types.aws_gir_api_string.AwsGirApiString"]
    """<p>The error message that describes the exception.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ServiceQuotaExceededException_:
    out: ServiceQuotaExceededException_ = {}  # type: ignore[typeddict-item]
    if data.get("Type") is not None:
        out["type"] = data["Type"]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    return out


class ServiceQuotaExceededException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.lambdacore#ServiceQuotaExceededException``."""

    code: str | None = "ServiceQuotaExceededException"

    def __init__(
        self,
        data: ServiceQuotaExceededException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="ServiceQuotaExceededException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_json(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "ServiceQuotaExceededException":
        return cls(_deserialize_json(data), message, response=response)
