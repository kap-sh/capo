"""Generated from Smithy shape ``com.amazonaws.route53#CidrCollectionAlreadyExistsException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_route_53._protocol.xml import Element
from capo_route_53.errors import ServiceError

if TYPE_CHECKING:
    import capo_route_53.types.error_message


class CidrCollectionAlreadyExistsException_(TypedDict, closed=True):
    message: NotRequired["capo_route_53.types.error_message.ErrorMessage"]


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> CidrCollectionAlreadyExistsException_:
    out: CidrCollectionAlreadyExistsException_ = {}  # type: ignore[typeddict-item]
    child_message = el.find("Message")
    if child_message is not None:
        out["message"] = str(child_message.text or "")
    return out


class CidrCollectionAlreadyExistsException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.route53#CidrCollectionAlreadyExistsException``."""

    code: str | None = "CidrCollectionAlreadyExistsException"

    def __init__(
        self,
        data: CidrCollectionAlreadyExistsException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="CidrCollectionAlreadyExistsException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_xml(
        cls, el: Element, message: str | None = None, *, response: zapros.Response
    ) -> "CidrCollectionAlreadyExistsException":
        return cls(_deserialize_xml(el), message, response=response)
