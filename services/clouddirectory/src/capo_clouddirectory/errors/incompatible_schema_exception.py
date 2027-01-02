"""Generated from Smithy shape ``com.amazonaws.clouddirectory#IncompatibleSchemaException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_clouddirectory.errors import ServiceError

if TYPE_CHECKING:
    import capo_clouddirectory.types.exception_message


class IncompatibleSchemaException_(TypedDict, closed=True):
    message: NotRequired["capo_clouddirectory.types.exception_message.ExceptionMessage"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> IncompatibleSchemaException_:
    out: IncompatibleSchemaException_ = {}  # type: ignore[typeddict-item]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    return out


class IncompatibleSchemaException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.clouddirectory#IncompatibleSchemaException``."""

    code: str | None = "IncompatibleSchemaException"

    def __init__(
        self,
        data: IncompatibleSchemaException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="IncompatibleSchemaException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_json(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "IncompatibleSchemaException":
        return cls(_deserialize_json(data), message, response=response)
