"""Generated from Smithy shape ``com.amazonaws.simpledbv2#NoSuchExportException``."""

import zapros
from typing_extensions import TypedDict

from capo_simpledbv2.errors import ServiceError


class NoSuchExportException_(TypedDict, closed=True):
    message: "str"


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> NoSuchExportException_:
    out: NoSuchExportException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    else:
        out["message"] = ""
    return out


class NoSuchExportException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.simpledbv2#NoSuchExportException``."""

    code: str | None = "NoSuchExportException"

    def __init__(
        self,
        data: NoSuchExportException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="NoSuchExportException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_json(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "NoSuchExportException":
        return cls(_deserialize_json(data), message, response=response)
