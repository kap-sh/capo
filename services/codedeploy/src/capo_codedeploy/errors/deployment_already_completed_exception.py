"""Generated from Smithy shape ``com.amazonaws.codedeploy#DeploymentAlreadyCompletedException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_codedeploy.errors import ServiceError

if TYPE_CHECKING:
    import capo_codedeploy.types.message


class DeploymentAlreadyCompletedException_(TypedDict, closed=True):
    message: NotRequired["capo_codedeploy.types.message.Message"]
    """<p>The message that corresponds to the exception thrown by CodeDeploy.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DeploymentAlreadyCompletedException_:
    out: DeploymentAlreadyCompletedException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> DeploymentAlreadyCompletedException_:
    out: DeploymentAlreadyCompletedException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out


class DeploymentAlreadyCompletedException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.codedeploy#DeploymentAlreadyCompletedException``."""

    code: str | None = "DeploymentAlreadyCompletedException"

    def __init__(
        self,
        data: DeploymentAlreadyCompletedException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="DeploymentAlreadyCompletedException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_aws_json_1_1(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "DeploymentAlreadyCompletedException":
        return cls(_deserialize_aws_json_1_1(data), message, response=response)

    @classmethod
    def _from_cbor(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "DeploymentAlreadyCompletedException":
        return cls(_deserialize_cbor(data), message, response=response)
