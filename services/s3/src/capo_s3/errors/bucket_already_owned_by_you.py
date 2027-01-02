"""Generated from Smithy shape ``com.amazonaws.s3#BucketAlreadyOwnedByYou``."""

import zapros
from typing_extensions import TypedDict

from capo_s3._protocol.xml import Element
from capo_s3.errors import ServiceError


class BucketAlreadyOwnedByYou_(TypedDict, closed=True):
    pass


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> BucketAlreadyOwnedByYou_:
    out: BucketAlreadyOwnedByYou_ = {}  # type: ignore[typeddict-item]
    return out


class BucketAlreadyOwnedByYou(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.s3#BucketAlreadyOwnedByYou``."""

    code: str | None = "BucketAlreadyOwnedByYou"

    def __init__(
        self,
        data: BucketAlreadyOwnedByYou_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="BucketAlreadyOwnedByYou",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_xml(
        cls, el: Element, message: str | None = None, *, response: zapros.Response
    ) -> "BucketAlreadyOwnedByYou":
        return cls(_deserialize_xml(el), message, response=response)
