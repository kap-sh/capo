"""Generated from Smithy shape ``com.amazonaws.medialive#UnprocessableEntityException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_medialive.errors import ServiceError

if TYPE_CHECKING:
    import capo_medialive.types.__list_of_validation_error
    import capo_medialive.types.__string


class UnprocessableEntityException_(TypedDict, closed=True):
    message: NotRequired["capo_medialive.types.__string.__string"]
    """The error message."""
    validation_errors: NotRequired[
        "capo_medialive.types.__list_of_validation_error.__listOfValidationError"
    ]
    """A collection of validation error responses."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UnprocessableEntityException_:
    out: UnprocessableEntityException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    if data.get("validationErrors") is not None:
        import capo_medialive.types.__list_of_validation_error

        out["validation_errors"] = (
            capo_medialive.types.__list_of_validation_error._deserialize_json(
                data["validationErrors"]
            )
        )
    return out


class UnprocessableEntityException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.medialive#UnprocessableEntityException``."""

    code: str | None = "UnprocessableEntityException"

    def __init__(
        self,
        data: UnprocessableEntityException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="UnprocessableEntityException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_json(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "UnprocessableEntityException":
        return cls(_deserialize_json(data), message, response=response)
