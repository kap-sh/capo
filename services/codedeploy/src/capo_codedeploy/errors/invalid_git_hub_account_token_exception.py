"""Generated from Smithy shape ``com.amazonaws.codedeploy#InvalidGitHubAccountTokenException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_codedeploy.errors import ServiceError

if TYPE_CHECKING:
    import capo_codedeploy.types.message


class InvalidGitHubAccountTokenException_(TypedDict, closed=True):
    message: NotRequired["capo_codedeploy.types.message.Message"]
    """<p>The message that corresponds to the exception thrown by CodeDeploy.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> InvalidGitHubAccountTokenException_:
    out: InvalidGitHubAccountTokenException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> InvalidGitHubAccountTokenException_:
    out: InvalidGitHubAccountTokenException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out


class InvalidGitHubAccountTokenException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.codedeploy#InvalidGitHubAccountTokenException``."""

    code: str | None = "InvalidGitHubAccountTokenException"

    def __init__(
        self,
        data: InvalidGitHubAccountTokenException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="InvalidGitHubAccountTokenException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_aws_json_1_1(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "InvalidGitHubAccountTokenException":
        return cls(_deserialize_aws_json_1_1(data), message, response=response)

    @classmethod
    def _from_cbor(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "InvalidGitHubAccountTokenException":
        return cls(_deserialize_cbor(data), message, response=response)
