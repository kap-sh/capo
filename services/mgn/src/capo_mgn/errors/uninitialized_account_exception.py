"""Generated from Smithy shape ``com.amazonaws.mgn#UninitializedAccountException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_mgn.errors import ServiceError

if TYPE_CHECKING:
    import capo_mgn.types.large_bounded_string


class UninitializedAccountException_(TypedDict, closed=True):
    message: NotRequired["capo_mgn.types.large_bounded_string.LargeBoundedString"]
    code: NotRequired["capo_mgn.types.large_bounded_string.LargeBoundedString"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UninitializedAccountException_:
    out: UninitializedAccountException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    if data.get("code") is not None:
        out["code"] = data["code"]
    return out


class UninitializedAccountException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.mgn#UninitializedAccountException``."""

    code: str | None = "UninitializedAccountException"

    def __init__(
        self,
        data: UninitializedAccountException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="UninitializedAccountException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_json(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "UninitializedAccountException":
        return cls(_deserialize_json(data), message, response=response)
