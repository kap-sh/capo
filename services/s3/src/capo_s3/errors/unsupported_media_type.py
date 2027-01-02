"""Generated from Smithy shape ``com.amazonaws.s3#UnsupportedMediaType``."""

import zapros
from typing_extensions import TypedDict

from capo_s3._protocol.xml import Element
from capo_s3.errors import ServiceError


class UnsupportedMediaType_(TypedDict, closed=True):
    pass


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> UnsupportedMediaType_:
    out: UnsupportedMediaType_ = {}  # type: ignore[typeddict-item]
    return out


class UnsupportedMediaType(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.s3#UnsupportedMediaType``."""

    code: str | None = "UnsupportedMediaType"

    def __init__(
        self,
        data: UnsupportedMediaType_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="UnsupportedMediaType",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_xml(
        cls, el: Element, message: str | None = None, *, response: zapros.Response
    ) -> "UnsupportedMediaType":
        return cls(_deserialize_xml(el), message, response=response)
