"""Generated from Smithy shape ``com.amazonaws.s3control#BucketAlreadyExists``."""

import zapros
from typing_extensions import TypedDict

from capo_s3_control._protocol.xml import Element
from capo_s3_control.errors import ServiceError


class BucketAlreadyExists_(TypedDict, closed=True):
    pass


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> BucketAlreadyExists_:
    out: BucketAlreadyExists_ = {}  # type: ignore[typeddict-item]
    return out


class BucketAlreadyExists(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.s3control#BucketAlreadyExists``."""

    code: str | None = "BucketAlreadyExists"

    def __init__(
        self,
        data: BucketAlreadyExists_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="BucketAlreadyExists",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_xml(
        cls, el: Element, message: str | None = None, *, response: zapros.Response
    ) -> "BucketAlreadyExists":
        return cls(_deserialize_xml(el), message, response=response)
