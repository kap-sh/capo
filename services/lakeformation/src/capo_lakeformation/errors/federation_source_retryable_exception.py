"""Generated from Smithy shape ``com.amazonaws.lakeformation#FederationSourceRetryableException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_lakeformation.errors import ServiceError

if TYPE_CHECKING:
    import capo_lakeformation.types.message_string


class FederationSourceRetryableException_(TypedDict, closed=True):
    message: NotRequired["capo_lakeformation.types.message_string.MessageString"]
    """<p>The error message that the federation source returned, which describes why the request failed.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: FederationSourceRetryableException_) -> dict:
    out: dict = {}
    if "message" in value:
        out["Message"] = value["message"]
    return out


def deserialize_json(data: dict) -> FederationSourceRetryableException_:
    out: FederationSourceRetryableException_ = {}  # type: ignore[typeddict-item]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    return out


class FederationSourceRetryableException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.lakeformation#FederationSourceRetryableException``."""

    code: str | None = "FederationSourceRetryableException"

    def __init__(
        self,
        data: FederationSourceRetryableException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="FederationSourceRetryableException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def from_json(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "FederationSourceRetryableException":
        return cls(deserialize_json(data), message, response=response)
