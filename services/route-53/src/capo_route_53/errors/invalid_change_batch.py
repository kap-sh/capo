"""Generated from Smithy shape ``com.amazonaws.route53#InvalidChangeBatch``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_route_53._protocol.xml import Element
from capo_route_53.errors import ServiceError

if TYPE_CHECKING:
    import capo_route_53.types.error_message
    import capo_route_53.types.error_messages


class InvalidChangeBatch_(TypedDict, closed=True):
    messages: NotRequired["capo_route_53.types.error_messages.ErrorMessages"]
    """<p></p>"""
    message: NotRequired["capo_route_53.types.error_message.ErrorMessage"]


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> InvalidChangeBatch_:
    out: InvalidChangeBatch_ = {}  # type: ignore[typeddict-item]
    child_messages = el.find("messages")
    if child_messages is not None:
        import capo_route_53.types.error_messages

        out["messages"] = capo_route_53.types.error_messages._deserialize_xml(
            child_messages
        )
    child_message = el.find("message")
    if child_message is not None:
        out["message"] = str(child_message.text or "")
    return out


class InvalidChangeBatch(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.route53#InvalidChangeBatch``."""

    code: str | None = "InvalidChangeBatch"

    def __init__(
        self,
        data: InvalidChangeBatch_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="InvalidChangeBatch",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_xml(
        cls, el: Element, message: str | None = None, *, response: zapros.Response
    ) -> "InvalidChangeBatch":
        return cls(_deserialize_xml(el), message, response=response)
