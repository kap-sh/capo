"""Generated from Smithy shape ``com.amazonaws.wickr#ValidationError``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_wickr.errors import ServiceError

if TYPE_CHECKING:
    import capo_wickr.types.error_detail_list
    import capo_wickr.types.generic_string


class ValidationError_(TypedDict, closed=True):
    reasons: NotRequired["capo_wickr.types.error_detail_list.ErrorDetailList"]
    """<p>A list of validation error details, where each item identifies a specific field that failed validation and explains the reason for the failure.</p>"""
    message: NotRequired["capo_wickr.types.generic_string.GenericString"]
    """<p>A message describing the validation error error that occurred.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ValidationError_:
    out: ValidationError_ = {}  # type: ignore[typeddict-item]
    if data.get("reasons") is not None:
        import capo_wickr.types.error_detail_list

        out["reasons"] = capo_wickr.types.error_detail_list._deserialize_json(
            data["reasons"]
        )
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out


class ValidationError(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.wickr#ValidationError``."""

    code: str | None = "ValidationError"

    def __init__(
        self,
        data: ValidationError_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="ValidationError",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_json(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "ValidationError":
        return cls(_deserialize_json(data), message, response=response)
