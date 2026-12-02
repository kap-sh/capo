"""Generated from Smithy shape ``com.amazonaws.s3#NoSuchPart``."""

import zapros
from typing_extensions import TypedDict

from capo_s3._protocol.xml import Element, SubElement
from capo_s3.errors import ServiceError


class NoSuchPart_(TypedDict, closed=True):
    pass


# --- restXml ser/de ---
def serialize_xml(value: NoSuchPart_, parent: Element, tag: str) -> None:
    SubElement(parent, tag)


def deserialize_xml(el: Element) -> NoSuchPart_:
    out: NoSuchPart_ = {}  # type: ignore[typeddict-item]
    return out


class NoSuchPart(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.s3#NoSuchPart``."""

    code: str | None = "NoSuchPart"

    def __init__(
        self,
        data: NoSuchPart_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="NoSuchPart",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def from_xml(
        cls, el: Element, message: str | None = None, *, response: zapros.Response
    ) -> "NoSuchPart":
        return cls(deserialize_xml(el), message, response=response)
