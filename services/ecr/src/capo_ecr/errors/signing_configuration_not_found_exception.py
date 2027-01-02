"""Generated from Smithy shape ``com.amazonaws.ecr#SigningConfigurationNotFoundException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_ecr.errors import ServiceError

if TYPE_CHECKING:
    import capo_ecr.types.exception_message


class SigningConfigurationNotFoundException_(TypedDict, closed=True):
    message: NotRequired["capo_ecr.types.exception_message.ExceptionMessage"]
    """<p>The error message associated with the exception.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> SigningConfigurationNotFoundException_:
    out: SigningConfigurationNotFoundException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out


class SigningConfigurationNotFoundException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.ecr#SigningConfigurationNotFoundException``."""

    code: str | None = "SigningConfigurationNotFoundException"

    def __init__(
        self,
        data: SigningConfigurationNotFoundException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="SigningConfigurationNotFoundException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_aws_json_1_1(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "SigningConfigurationNotFoundException":
        return cls(_deserialize_aws_json_1_1(data), message, response=response)
