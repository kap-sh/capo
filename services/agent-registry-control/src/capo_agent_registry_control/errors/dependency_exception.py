"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#DependencyException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_agent_registry_control.errors import ServiceError

if TYPE_CHECKING:
    import capo_agent_registry_control.types.error_message


class DependencyException_(TypedDict, closed=True):
    message: NotRequired["capo_agent_registry_control.types.error_message.errorMessage"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DependencyException_:
    out: DependencyException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out


class DependencyException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.agentregistrycontrol#DependencyException``."""

    code: str | None = "DependencyException"

    def __init__(
        self,
        data: DependencyException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "server",
            is_throttling_error=False,
            is_retryable=True,
            code="DependencyException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_json(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "DependencyException":
        return cls(_deserialize_json(data), message, response=response)
