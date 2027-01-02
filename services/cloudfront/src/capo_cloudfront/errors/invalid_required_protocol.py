"""Generated from Smithy shape ``com.amazonaws.cloudfront#InvalidRequiredProtocol``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_cloudfront._protocol.xml import Element
from capo_cloudfront.errors import ServiceError

if TYPE_CHECKING:
    import capo_cloudfront.types.string


class InvalidRequiredProtocol_(TypedDict, closed=True):
    message: NotRequired["capo_cloudfront.types.string.string"]


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> InvalidRequiredProtocol_:
    out: InvalidRequiredProtocol_ = {}  # type: ignore[typeddict-item]
    child_message = el.find("Message")
    if child_message is not None:
        out["message"] = str(child_message.text or "")
    return out


class InvalidRequiredProtocol(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.cloudfront#InvalidRequiredProtocol``."""

    code: str | None = "InvalidRequiredProtocol"

    def __init__(
        self,
        data: InvalidRequiredProtocol_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="InvalidRequiredProtocol",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_xml(
        cls, el: Element, message: str | None = None, *, response: zapros.Response
    ) -> "InvalidRequiredProtocol":
        return cls(_deserialize_xml(el), message, response=response)
