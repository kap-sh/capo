"""Generated from Smithy shape ``com.amazonaws.credentialbrokercontrol#ConflictException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_credentialbroker_control.errors import ServiceError

if TYPE_CHECKING:
    import capo_credentialbroker_control.types.conflict_exception_reason


class ConflictException_(TypedDict, closed=True):
    message: "str"
    resource_id: NotRequired["str"]
    """<p>The identifier of the resource the request conflicted with, when the service attributes the conflict to a single resource.</p>"""
    resource_type: NotRequired["str"]
    """<p>The type of the resource named by <code>resourceId</code>, when present.</p>"""
    reason: "capo_credentialbroker_control.types.conflict_exception_reason.ConflictExceptionReason"


# --- restJson1 ser/de ---
def serialize_json(value: ConflictException_) -> dict:
    out: dict = {}
    out["message"] = value["message"]
    if "resource_id" in value:
        out["resourceId"] = value["resource_id"]
    if "resource_type" in value:
        out["resourceType"] = value["resource_type"]
    import capo_credentialbroker_control.types.conflict_exception_reason

    out["reason"] = (
        capo_credentialbroker_control.types.conflict_exception_reason.serialize_json(
            value["reason"]
        )
    )
    return out


def deserialize_json(data: dict) -> ConflictException_:
    out: ConflictException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    else:
        out["message"] = ""
    if data.get("resourceId") is not None:
        out["resource_id"] = data["resourceId"]
    if data.get("resourceType") is not None:
        out["resource_type"] = data["resourceType"]
    if data.get("reason") is not None:
        import capo_credentialbroker_control.types.conflict_exception_reason

        out["reason"] = (
            capo_credentialbroker_control.types.conflict_exception_reason.deserialize_json(
                data["reason"]
            )
        )
    else:
        import typing

        out["reason"] = typing.cast(
            "capo_credentialbroker_control.types.conflict_exception_reason.ConflictExceptionReason",
            "",
        )
    return out


class ConflictException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.credentialbrokercontrol#ConflictException``."""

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
