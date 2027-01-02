"""Generated from Smithy shape ``com.amazonaws.s3#NoSuchUpload``."""

import zapros
from typing_extensions import TypedDict

from capo_s3._protocol.xml import Element
from capo_s3.errors import ServiceError


class NoSuchUpload_(TypedDict, closed=True):
    pass


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> NoSuchUpload_:
    out: NoSuchUpload_ = {}  # type: ignore[typeddict-item]
    return out


class NoSuchUpload(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.s3#NoSuchUpload``."""

    code: str | None = "NoSuchUpload"

    def __init__(
        self,
        data: NoSuchUpload_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="NoSuchUpload",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_xml(
        cls, el: Element, message: str | None = None, *, response: zapros.Response
    ) -> "NoSuchUpload":
        return cls(_deserialize_xml(el), message, response=response)
