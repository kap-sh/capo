"""Generated from Smithy shape ``com.amazonaws.mq#InternalServerErrorException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_mq.errors import ServiceError

if TYPE_CHECKING:
    import capo_mq.types.__list_of_resource_share_error
    import capo_mq.types.__string


class InternalServerErrorException_(TypedDict, closed=True):
    error_attribute: NotRequired["capo_mq.types.__string.__string"]
    """<p>The attribute which caused the error.</p>"""
    message: NotRequired["capo_mq.types.__string.__string"]
    """<p>The explanation of the error.</p>"""
    resource_share_errors: NotRequired[
        "capo_mq.types.__list_of_resource_share_error.__listOfResourceShareError"
    ]
    """<p>The list of resource share errors.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> InternalServerErrorException_:
    out: InternalServerErrorException_ = {}  # type: ignore[typeddict-item]
    if data.get("errorAttribute") is not None:
        out["error_attribute"] = data["errorAttribute"]
    if data.get("message") is not None:
        out["message"] = data["message"]
    if data.get("resourceShareErrors") is not None:
        import capo_mq.types.__list_of_resource_share_error

        out["resource_share_errors"] = (
            capo_mq.types.__list_of_resource_share_error._deserialize_json(
                data["resourceShareErrors"]
            )
        )
    return out


class InternalServerErrorException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.mq#InternalServerErrorException``."""

    code: str | None = "InternalServerErrorException"

    def __init__(
        self,
        data: InternalServerErrorException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "server",
            is_throttling_error=False,
            is_retryable=False,
            code="InternalServerErrorException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_json(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "InternalServerErrorException":
        return cls(_deserialize_json(data), message, response=response)
