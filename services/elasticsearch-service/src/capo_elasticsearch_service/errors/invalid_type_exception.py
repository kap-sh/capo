"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#InvalidTypeException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_elasticsearch_service.errors import ServiceError

if TYPE_CHECKING:
    import capo_elasticsearch_service.types.error_message


class InvalidTypeException_(TypedDict, closed=True):
    message: NotRequired["capo_elasticsearch_service.types.error_message.ErrorMessage"]
    """<p>A description of the error.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> InvalidTypeException_:
    out: InvalidTypeException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out


class InvalidTypeException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.elasticsearchservice#InvalidTypeException``."""

    code: str | None = "InvalidTypeException"

    def __init__(
        self,
        data: InvalidTypeException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="InvalidTypeException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_json(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "InvalidTypeException":
        return cls(_deserialize_json(data), message, response=response)
