"""Generated from Smithy shape ``com.amazonaws.cloudtraildata#DuplicatedAuditEventId``."""

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_cloudtrail_data.errors import ServiceError


class DuplicatedAuditEventId_(TypedDict, closed=True):
    message: NotRequired["str"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DuplicatedAuditEventId_:
    out: DuplicatedAuditEventId_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out


class DuplicatedAuditEventId(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.cloudtraildata#DuplicatedAuditEventId``."""

    code: str | None = "DuplicatedAuditEventId"

    def __init__(
        self,
        data: DuplicatedAuditEventId_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="DuplicatedAuditEventId",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_json(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "DuplicatedAuditEventId":
        return cls(_deserialize_json(data), message, response=response)
