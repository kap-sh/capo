"""Generated from Smithy shape ``com.amazonaws.credentialbrokercontrol#AccessDeniedException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_credentialbroker_control.errors import ServiceError

if TYPE_CHECKING:
    import capo_credentialbroker_control.types.access_denied_reason


class AccessDeniedException_(TypedDict, closed=True):
    message: "str"
    reason: NotRequired[
        "capo_credentialbroker_control.types.access_denied_reason.AccessDeniedReason"
    ]


# --- restJson1 ser/de ---
def serialize_json(value: AccessDeniedException_) -> dict:
    out: dict = {}
    out["message"] = value["message"]
    if "reason" in value:
        import capo_credentialbroker_control.types.access_denied_reason

        out["reason"] = (
            capo_credentialbroker_control.types.access_denied_reason.serialize_json(
                value["reason"]
            )
        )
    return out


def deserialize_json(data: dict) -> AccessDeniedException_:
    out: AccessDeniedException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    else:
        out["message"] = ""
    if data.get("reason") is not None:
        import capo_credentialbroker_control.types.access_denied_reason

        out["reason"] = (
            capo_credentialbroker_control.types.access_denied_reason.deserialize_json(
                data["reason"]
            )
        )
    return out


class AccessDeniedException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.credentialbrokercontrol#AccessDeniedException``."""

    code: str | None = "AccessDeniedException"

    def __init__(
        self,
        data: AccessDeniedException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="AccessDeniedException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def from_json(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "AccessDeniedException":
        return cls(deserialize_json(data), message, response=response)
