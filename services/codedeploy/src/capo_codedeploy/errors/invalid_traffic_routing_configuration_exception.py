"""Generated from Smithy shape ``com.amazonaws.codedeploy#InvalidTrafficRoutingConfigurationException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_codedeploy.errors import ServiceError

if TYPE_CHECKING:
    import capo_codedeploy.types.message


class InvalidTrafficRoutingConfigurationException_(TypedDict, closed=True):
    message: NotRequired["capo_codedeploy.types.message.Message"]
    """<p>The message that corresponds to the exception thrown by CodeDeploy.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: dict,
) -> InvalidTrafficRoutingConfigurationException_:
    out: InvalidTrafficRoutingConfigurationException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> InvalidTrafficRoutingConfigurationException_:
    out: InvalidTrafficRoutingConfigurationException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out


class InvalidTrafficRoutingConfigurationException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.codedeploy#InvalidTrafficRoutingConfigurationException``."""

    code: str | None = "InvalidTrafficRoutingConfigurationException"

    def __init__(
        self,
        data: InvalidTrafficRoutingConfigurationException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="InvalidTrafficRoutingConfigurationException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_aws_json_1_1(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "InvalidTrafficRoutingConfigurationException":
        return cls(_deserialize_aws_json_1_1(data), message, response=response)

    @classmethod
    def _from_cbor(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "InvalidTrafficRoutingConfigurationException":
        return cls(_deserialize_cbor(data), message, response=response)
