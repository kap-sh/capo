"""Generated from Smithy shape ``com.amazonaws.appmonetization#RevisionConflictException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import TypedDict

from capo_appmonetization.errors import ServiceError

if TYPE_CHECKING:
    import capo_appmonetization.types.error_message
    import capo_appmonetization.types.revision


class RevisionConflictException_(TypedDict, closed=True):
    message: "capo_appmonetization.types.error_message.ErrorMessage"
    """Human-readable description of the revision conflict."""
    current_revision: "capo_appmonetization.types.revision.Revision"
    """Current revision, so the client can retry without a separate read."""


# --- restJson1 ser/de ---
def serialize_json(value: RevisionConflictException_) -> dict:
    out: dict = {}
    out["message"] = value["message"]
    out["currentRevision"] = value["current_revision"]
    return out


def deserialize_json(data: dict) -> RevisionConflictException_:
    out: RevisionConflictException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    else:
        out["message"] = ""
    if data.get("currentRevision") is not None:
        out["current_revision"] = data["currentRevision"]
    else:
        out["current_revision"] = 0
    return out


class RevisionConflictException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.appmonetization#RevisionConflictException``."""

    code: str | None = "RevisionConflictException"

    def __init__(
        self,
        data: RevisionConflictException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="RevisionConflictException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def from_json(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "RevisionConflictException":
        return cls(deserialize_json(data), message, response=response)
