"""Generated from Smithy shape ``com.amazonaws.s3#ObjectNotInActiveTierError``."""

import zapros
from typing_extensions import TypedDict

from capo_s3._protocol.xml import Element
from capo_s3.errors import ServiceError


class ObjectNotInActiveTierError_(TypedDict, closed=True):
    pass


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> ObjectNotInActiveTierError_:
    out: ObjectNotInActiveTierError_ = {}  # type: ignore[typeddict-item]
    return out


class ObjectNotInActiveTierError(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.s3#ObjectNotInActiveTierError``."""

    code: str | None = "ObjectNotInActiveTierError"

    def __init__(
        self,
        data: ObjectNotInActiveTierError_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="ObjectNotInActiveTierError",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_xml(
        cls, el: Element, message: str | None = None, *, response: zapros.Response
    ) -> "ObjectNotInActiveTierError":
        return cls(_deserialize_xml(el), message, response=response)
