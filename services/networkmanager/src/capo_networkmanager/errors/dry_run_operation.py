"""Generated from Smithy shape ``com.amazonaws.networkmanager#DryRunOperation``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import TypedDict

from capo_networkmanager.errors import ServiceError

if TYPE_CHECKING:
    import capo_networkmanager.types.server_side_string


class DryRunOperation_(TypedDict, closed=True):
    message: "capo_networkmanager.types.server_side_string.ServerSideString"


# --- restJson1 ser/de ---
def serialize_json(value: DryRunOperation_) -> dict:
    out: dict = {}
    out["Message"] = value["message"]
    return out


def deserialize_json(data: dict) -> DryRunOperation_:
    out: DryRunOperation_ = {}  # type: ignore[typeddict-item]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    else:
        out["message"] = ""
    return out


class DryRunOperation(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.networkmanager#DryRunOperation``."""

    code: str | None = "DryRunOperation"

    def __init__(
        self,
        data: DryRunOperation_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="DryRunOperation",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def from_json(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "DryRunOperation":
        return cls(deserialize_json(data), message, response=response)
