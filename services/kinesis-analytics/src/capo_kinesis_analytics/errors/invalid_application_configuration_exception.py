"""Generated from Smithy shape ``com.amazonaws.kinesisanalytics#InvalidApplicationConfigurationException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_kinesis_analytics.errors import ServiceError

if TYPE_CHECKING:
    import capo_kinesis_analytics.types.error_message


class InvalidApplicationConfigurationException_(TypedDict, closed=True):
    message: NotRequired["capo_kinesis_analytics.types.error_message.ErrorMessage"]
    """<p>test</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> InvalidApplicationConfigurationException_:
    out: InvalidApplicationConfigurationException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out


class InvalidApplicationConfigurationException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.kinesisanalytics#InvalidApplicationConfigurationException``."""

    code: str | None = "InvalidApplicationConfigurationException"

    def __init__(
        self,
        data: InvalidApplicationConfigurationException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="InvalidApplicationConfigurationException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_aws_json_1_1(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "InvalidApplicationConfigurationException":
        return cls(_deserialize_aws_json_1_1(data), message, response=response)
