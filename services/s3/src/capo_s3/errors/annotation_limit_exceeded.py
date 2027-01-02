"""Generated from Smithy shape ``com.amazonaws.s3#AnnotationLimitExceeded``."""

import zapros
from typing_extensions import TypedDict

from capo_s3._protocol.xml import Element
from capo_s3.errors import ServiceError


class AnnotationLimitExceeded_(TypedDict, closed=True):
    pass


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> AnnotationLimitExceeded_:
    out: AnnotationLimitExceeded_ = {}  # type: ignore[typeddict-item]
    return out


class AnnotationLimitExceeded(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.s3#AnnotationLimitExceeded``."""

    code: str | None = "AnnotationLimitExceeded"

    def __init__(
        self,
        data: AnnotationLimitExceeded_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="AnnotationLimitExceeded",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_xml(
        cls, el: Element, message: str | None = None, *, response: zapros.Response
    ) -> "AnnotationLimitExceeded":
        return cls(_deserialize_xml(el), message, response=response)
