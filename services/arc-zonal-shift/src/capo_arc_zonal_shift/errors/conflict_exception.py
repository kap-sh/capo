"""Generated from Smithy shape ``com.amazonaws.arczonalshift#ConflictException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_arc_zonal_shift.errors import ServiceError

if TYPE_CHECKING:
    import capo_arc_zonal_shift.types.conflict_exception_reason


class ConflictException_(TypedDict, closed=True):
    message: "str"
    reason: (
        "capo_arc_zonal_shift.types.conflict_exception_reason.ConflictExceptionReason"
    )
    """<p>The reason for the conflict exception.</p>"""
    zonal_shift_id: NotRequired["str"]
    """<p>The zonal shift ID associated with the conflict exception.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ConflictException_:
    out: ConflictException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    else:
        out["message"] = ""
    if data.get("reason") is not None:
        import capo_arc_zonal_shift.types.conflict_exception_reason

        out["reason"] = (
            capo_arc_zonal_shift.types.conflict_exception_reason._deserialize_json(
                data["reason"]
            )
        )
    else:
        import typing

        out["reason"] = typing.cast(
            "capo_arc_zonal_shift.types.conflict_exception_reason.ConflictExceptionReason",
            "",
        )
    if data.get("zonalShiftId") is not None:
        out["zonal_shift_id"] = data["zonalShiftId"]
    return out


class ConflictException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.arczonalshift#ConflictException``."""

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
    def _from_json(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "ConflictException":
        return cls(_deserialize_json(data), message, response=response)
