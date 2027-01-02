"""Generated from Smithy shape ``com.amazonaws.cloudfront#InvalidDefaultRootObject``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_cloudfront._protocol.xml import Element
from capo_cloudfront.errors import ServiceError

if TYPE_CHECKING:
    import capo_cloudfront.types.string


class InvalidDefaultRootObject_(TypedDict, closed=True):
    message: NotRequired["capo_cloudfront.types.string.string"]


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> InvalidDefaultRootObject_:
    out: InvalidDefaultRootObject_ = {}  # type: ignore[typeddict-item]
    child_message = el.find("Message")
    if child_message is not None:
        out["message"] = str(child_message.text or "")
    return out


class InvalidDefaultRootObject(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.cloudfront#InvalidDefaultRootObject``."""

    code: str | None = "InvalidDefaultRootObject"

    def __init__(
        self,
        data: InvalidDefaultRootObject_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="InvalidDefaultRootObject",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_xml(
        cls, el: Element, message: str | None = None, *, response: zapros.Response
    ) -> "InvalidDefaultRootObject":
        return cls(_deserialize_xml(el), message, response=response)
