"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#InvalidInputException``."""

import zapros
from typing_extensions import TypedDict

from capo_bedrock_agentcore.errors import ServiceError


class InvalidInputException_(TypedDict, closed=True):
    message: "str"


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> InvalidInputException_:
    out: InvalidInputException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    else:
        out["message"] = ""
    return out


class InvalidInputException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.bedrockagentcore#InvalidInputException``."""

    code: str | None = "InvalidInputException"

    def __init__(
        self,
        data: InvalidInputException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="InvalidInputException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_json(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "InvalidInputException":
        return cls(_deserialize_json(data), message, response=response)
