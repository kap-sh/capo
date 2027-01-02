"""Generated from Smithy shape ``com.amazonaws.lambdacore#NetworkConnectorLimitExceededException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_lambda_core.errors import ServiceError

if TYPE_CHECKING:
    import capo_lambda_core.types.aws_gir_api_string


class NetworkConnectorLimitExceededException_(TypedDict, closed=True):
    type: NotRequired["capo_lambda_core.types.aws_gir_api_string.AwsGirApiString"]
    """<p>The exception type.</p>"""
    message: NotRequired["capo_lambda_core.types.aws_gir_api_string.AwsGirApiString"]
    """<p>The account has reached the maximum number of network connectors allowed.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> NetworkConnectorLimitExceededException_:
    out: NetworkConnectorLimitExceededException_ = {}  # type: ignore[typeddict-item]
    if data.get("Type") is not None:
        out["type"] = data["Type"]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out


class NetworkConnectorLimitExceededException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.lambdacore#NetworkConnectorLimitExceededException``."""

    code: str | None = "NetworkConnectorLimitExceededException"

    def __init__(
        self,
        data: NetworkConnectorLimitExceededException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="NetworkConnectorLimitExceededException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_json(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "NetworkConnectorLimitExceededException":
        return cls(_deserialize_json(data), message, response=response)
