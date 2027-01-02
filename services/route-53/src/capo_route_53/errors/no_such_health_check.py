"""Generated from Smithy shape ``com.amazonaws.route53#NoSuchHealthCheck``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_route_53._protocol.xml import Element
from capo_route_53.errors import ServiceError

if TYPE_CHECKING:
    import capo_route_53.types.error_message


class NoSuchHealthCheck_(TypedDict, closed=True):
    message: NotRequired["capo_route_53.types.error_message.ErrorMessage"]
    """<p></p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> NoSuchHealthCheck_:
    out: NoSuchHealthCheck_ = {}  # type: ignore[typeddict-item]
    child_message = el.find("message")
    if child_message is not None:
        out["message"] = str(child_message.text or "")
    return out


class NoSuchHealthCheck(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.route53#NoSuchHealthCheck``."""

    code: str | None = "NoSuchHealthCheck"

    def __init__(
        self,
        data: NoSuchHealthCheck_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="NoSuchHealthCheck",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_xml(
        cls, el: Element, message: str | None = None, *, response: zapros.Response
    ) -> "NoSuchHealthCheck":
        return cls(_deserialize_xml(el), message, response=response)
