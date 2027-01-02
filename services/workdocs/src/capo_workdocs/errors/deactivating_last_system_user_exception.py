"""Generated from Smithy shape ``com.amazonaws.workdocs#DeactivatingLastSystemUserException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_workdocs.errors import ServiceError

if TYPE_CHECKING:
    import capo_workdocs.types.error_message_type
    import capo_workdocs.types.exception_code_type


class DeactivatingLastSystemUserException_(TypedDict, closed=True):
    message: NotRequired["capo_workdocs.types.error_message_type.ErrorMessageType"]
    code: NotRequired["capo_workdocs.types.exception_code_type.ExceptionCodeType"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DeactivatingLastSystemUserException_:
    out: DeactivatingLastSystemUserException_ = {}  # type: ignore[typeddict-item]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    if data.get("Code") is not None:
        out["code"] = data["Code"]
    return out


class DeactivatingLastSystemUserException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.workdocs#DeactivatingLastSystemUserException``."""

    code: str | None = "DeactivatingLastSystemUserException"

    def __init__(
        self,
        data: DeactivatingLastSystemUserException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="DeactivatingLastSystemUserException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_json(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "DeactivatingLastSystemUserException":
        return cls(_deserialize_json(data), message, response=response)
