"""Generated from Smithy shape ``com.amazonaws.cloudfront#TooManyOriginCustomHeaders``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_cloudfront._protocol.xml import Element
from capo_cloudfront.errors import ServiceError

if TYPE_CHECKING:
    import capo_cloudfront.types.string


class TooManyOriginCustomHeaders_(TypedDict, closed=True):
    message: NotRequired["capo_cloudfront.types.string.string"]


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> TooManyOriginCustomHeaders_:
    out: TooManyOriginCustomHeaders_ = {}  # type: ignore[typeddict-item]
    child_message = el.find("Message")
    if child_message is not None:
        out["message"] = str(child_message.text or "")
    return out


class TooManyOriginCustomHeaders(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.cloudfront#TooManyOriginCustomHeaders``."""

    code: str | None = "TooManyOriginCustomHeaders"

    def __init__(
        self,
        data: TooManyOriginCustomHeaders_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="TooManyOriginCustomHeaders",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_xml(
        cls, el: Element, message: str | None = None, *, response: zapros.Response
    ) -> "TooManyOriginCustomHeaders":
        return cls(_deserialize_xml(el), message, response=response)
