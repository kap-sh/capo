"""Generated from Smithy shape ``com.amazonaws.cloudfront#CNAMEAlreadyExists``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_cloudfront._protocol.xml import Element
from capo_cloudfront.errors import ServiceError

if TYPE_CHECKING:
    import capo_cloudfront.types.string


class CNAMEAlreadyExists_(TypedDict, closed=True):
    message: NotRequired["capo_cloudfront.types.string.string"]


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> CNAMEAlreadyExists_:
    out: CNAMEAlreadyExists_ = {}  # type: ignore[typeddict-item]
    child_message = el.find("Message")
    if child_message is not None:
        out["message"] = str(child_message.text or "")
    return out


class CNAMEAlreadyExists(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.cloudfront#CNAMEAlreadyExists``."""

    code: str | None = "CNAMEAlreadyExists"

    def __init__(
        self,
        data: CNAMEAlreadyExists_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="CNAMEAlreadyExists",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_xml(
        cls, el: Element, message: str | None = None, *, response: zapros.Response
    ) -> "CNAMEAlreadyExists":
        return cls(_deserialize_xml(el), message, response=response)
