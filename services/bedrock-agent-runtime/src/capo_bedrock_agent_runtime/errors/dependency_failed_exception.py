"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#DependencyFailedException``."""

import json
from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_bedrock_agent_runtime._protocol.eventstream import Message
from capo_bedrock_agent_runtime.errors import ServiceError

if TYPE_CHECKING:
    import capo_bedrock_agent_runtime.types.non_blank_string


class DependencyFailedException_(TypedDict, closed=True):
    message: NotRequired[
        "capo_bedrock_agent_runtime.types.non_blank_string.NonBlankString"
    ]
    resource_name: NotRequired[
        "capo_bedrock_agent_runtime.types.non_blank_string.NonBlankString"
    ]
    """<p>The name of the dependency that caused the issue, such as Amazon Bedrock, Lambda, or STS.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DependencyFailedException_:
    out: DependencyFailedException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    if data.get("resourceName") is not None:
        out["resource_name"] = data["resourceName"]
    return out


class DependencyFailedException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.bedrockagentruntime#DependencyFailedException``."""

    code: str | None = "DependencyFailedException"

    def __init__(
        self,
        data: DependencyFailedException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="DependencyFailedException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_json(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "DependencyFailedException":
        return cls(_deserialize_json(data), message, response=response)


def _deserialize_event_json(message: Message) -> DependencyFailedException_:
    headers = message.headers  # noqa: F841
    payload = message.payload  # noqa: F841
    out: DependencyFailedException_ = {}  # type: ignore[typeddict-item]
    if payload:
        out = _deserialize_json(json.loads(payload))
    return out
