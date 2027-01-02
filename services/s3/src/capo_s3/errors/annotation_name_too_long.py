"""Generated from Smithy shape ``com.amazonaws.s3#AnnotationNameTooLong``."""

import zapros
from typing_extensions import TypedDict

from capo_s3._protocol.xml import Element
from capo_s3.errors import ServiceError


class AnnotationNameTooLong_(TypedDict, closed=True):
    pass


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> AnnotationNameTooLong_:
    out: AnnotationNameTooLong_ = {}  # type: ignore[typeddict-item]
    return out


class AnnotationNameTooLong(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.s3#AnnotationNameTooLong``."""

    code: str | None = "AnnotationNameTooLong"

    def __init__(
        self,
        data: AnnotationNameTooLong_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="AnnotationNameTooLong",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_xml(
        cls, el: Element, message: str | None = None, *, response: zapros.Response
    ) -> "AnnotationNameTooLong":
        return cls(_deserialize_xml(el), message, response=response)
