"""Generated from Smithy shape ``com.amazonaws.s3#InvalidRequest``."""

import zapros
from typing_extensions import TypedDict

from capo_s3._protocol.xml import Element
from capo_s3.errors import ServiceError


class InvalidRequest_(TypedDict, closed=True):
    pass


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> InvalidRequest_:
    out: InvalidRequest_ = {}  # type: ignore[typeddict-item]
    return out


class InvalidRequest(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.s3#InvalidRequest``."""

    code: str | None = "InvalidRequest"

    def __init__(
        self,
        data: InvalidRequest_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="InvalidRequest",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_xml(
        cls, el: Element, message: str | None = None, *, response: zapros.Response
    ) -> "InvalidRequest":
        return cls(_deserialize_xml(el), message, response=response)
