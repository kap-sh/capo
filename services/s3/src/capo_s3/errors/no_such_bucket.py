"""Generated from Smithy shape ``com.amazonaws.s3#NoSuchBucket``."""

import zapros
from typing_extensions import TypedDict

from capo_s3._protocol.xml import Element
from capo_s3.errors import ServiceError


class NoSuchBucket_(TypedDict, closed=True):
    pass


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> NoSuchBucket_:
    out: NoSuchBucket_ = {}  # type: ignore[typeddict-item]
    return out


class NoSuchBucket(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.s3#NoSuchBucket``."""

    code: str | None = "NoSuchBucket"

    def __init__(
        self,
        data: NoSuchBucket_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="NoSuchBucket",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_xml(
        cls, el: Element, message: str | None = None, *, response: zapros.Response
    ) -> "NoSuchBucket":
        return cls(_deserialize_xml(el), message, response=response)
