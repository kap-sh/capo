"""Generated from Smithy shape ``com.amazonaws.agentdiscovery#ThrottlingException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_agent_discovery.errors import ServiceError

if TYPE_CHECKING:
    import capo_agent_discovery.types.ard_error_code
    import capo_agent_discovery.types.error_message


class ThrottlingException_(TypedDict, closed=True):
    message: NotRequired["capo_agent_discovery.types.error_message.errorMessage"]
    error_code: NotRequired["capo_agent_discovery.types.ard_error_code.ArdErrorCode"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ThrottlingException_:
    out: ThrottlingException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    if data.get("errorCode") is not None:
        import capo_agent_discovery.types.ard_error_code

        out["error_code"] = capo_agent_discovery.types.ard_error_code._deserialize_json(
            data["errorCode"]
        )
    return out


class ThrottlingException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.agentdiscovery#ThrottlingException``."""

    code: str | None = "ThrottlingException"

    def __init__(
        self,
        data: ThrottlingException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=True,
            is_retryable=True,
            code="ThrottlingException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_json(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "ThrottlingException":
        return cls(_deserialize_json(data), message, response=response)
