"""Generated from Smithy shape ``com.amazonaws.cloudextensions#ConflictException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_cloudextensions.errors import ServiceError

if TYPE_CHECKING:
    import capo_cloudextensions.types.conflict


class ConflictException_(TypedDict, closed=True):
    message: "str"
    """A short summary that is the same for every ConflictException. Read conflict for the details."""
    conflict: NotRequired["capo_cloudextensions.types.conflict.Conflict"]
    """The details of the conflict."""


# --- restJson1 ser/de ---
def serialize_json(value: ConflictException_) -> dict:
    out: dict = {}
    out["message"] = value["message"]
    if "conflict" in value:
        import capo_cloudextensions.types.conflict

        out["conflict"] = capo_cloudextensions.types.conflict.serialize_json(
            value["conflict"]
        )
    return out


def deserialize_json(data: dict) -> ConflictException_:
    out: ConflictException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    else:
        out["message"] = ""
    if data.get("conflict") is not None:
        import capo_cloudextensions.types.conflict

        out["conflict"] = capo_cloudextensions.types.conflict.deserialize_json(
            data["conflict"]
        )
    return out


class ConflictException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.cloudextensions#ConflictException``."""

    code: str | None = "ConflictException"

    def __init__(
        self,
        data: ConflictException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="ConflictException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def from_json(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "ConflictException":
        return cls(deserialize_json(data), message, response=response)
