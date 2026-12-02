"""Generated from Smithy shape ``com.amazonaws.agentdiscovery#InternalServerException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_agent_discovery.errors import ServiceError

if TYPE_CHECKING:
    import capo_agent_discovery.types.ard_error_code
    import capo_agent_discovery.types.error_message


class InternalServerException_(TypedDict, closed=True):
    message: NotRequired["capo_agent_discovery.types.error_message.errorMessage"]
    error_code: NotRequired["capo_agent_discovery.types.ard_error_code.ArdErrorCode"]
    """ARD's Appendix B code on the ARD surface, `INTERNAL_ERROR`."""


# --- restJson1 ser/de ---
def serialize_json(value: InternalServerException_) -> dict:
    out: dict = {}
    if "message" in value:
        out["message"] = value["message"]
    if "error_code" in value:
        import capo_agent_discovery.types.ard_error_code

        out["errorCode"] = capo_agent_discovery.types.ard_error_code.serialize_json(
            value["error_code"]
        )
    return out


def deserialize_json(data: dict) -> InternalServerException_:
    out: InternalServerException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    if data.get("errorCode") is not None:
        import capo_agent_discovery.types.ard_error_code

        out["error_code"] = capo_agent_discovery.types.ard_error_code.deserialize_json(
            data["errorCode"]
        )
    return out


class InternalServerException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.agentdiscovery#InternalServerException``."""

    code: str | None = "InternalServerException"

    def __init__(
        self,
        data: InternalServerException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "server",
            is_throttling_error=False,
            is_retryable=False,
            code="InternalServerException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def from_json(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "InternalServerException":
        return cls(deserialize_json(data), message, response=response)
