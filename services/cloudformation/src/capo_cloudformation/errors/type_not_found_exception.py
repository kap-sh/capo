"""Generated from Smithy shape ``com.amazonaws.cloudformation#TypeNotFoundException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_cloudformation._protocol.xml import Element
from capo_cloudformation.errors import ServiceError

if TYPE_CHECKING:
    import capo_cloudformation.types.error_message


class TypeNotFoundException_(TypedDict, closed=True):
    message: NotRequired["capo_cloudformation.types.error_message.ErrorMessage"]
    """<p>A message with details about the error that occurred.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> TypeNotFoundException_:
    out: TypeNotFoundException_ = {}  # type: ignore[typeddict-item]
    child_message = el.find("Message")
    if child_message is not None:
        out["message"] = str(child_message.text or "")
    return out


class TypeNotFoundException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.cloudformation#TypeNotFoundException``."""

    code: str | None = "TypeNotFoundException"

    def __init__(
        self,
        data: TypeNotFoundException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="TypeNotFoundException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_query(
        cls, el: Element, message: str | None = None, *, response: zapros.Response
    ) -> "TypeNotFoundException":
        return cls(_deserialize_query(el), message, response=response)
