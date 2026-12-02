"""Generated from Smithy shape ``com.amazonaws.route53#FeatureNotEnabled``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_route_53._protocol.xml import Element, SubElement
from capo_route_53.errors import ServiceError

if TYPE_CHECKING:
    import capo_route_53.types.error_message


class FeatureNotEnabled_(TypedDict, closed=True):
    message: NotRequired["capo_route_53.types.error_message.ErrorMessage"]
    """<p>A message that explains which feature isn't turned on.</p>"""


# --- restXml ser/de ---
def serialize_xml(value: FeatureNotEnabled_, parent: Element, tag: str) -> None:
    el = SubElement(parent, tag)
    if "message" in value:
        SubElement(el, "message").text = str(value["message"])


def deserialize_xml(el: Element) -> FeatureNotEnabled_:
    out: FeatureNotEnabled_ = {}  # type: ignore[typeddict-item]
    child_message = el.find("message")
    if child_message is not None:
        out["message"] = str(child_message.text or "")
    return out


class FeatureNotEnabled(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.route53#FeatureNotEnabled``."""

    code: str | None = "FeatureNotEnabled"

    def __init__(
        self,
        data: FeatureNotEnabled_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="FeatureNotEnabled",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def from_xml(
        cls, el: Element, message: str | None = None, *, response: zapros.Response
    ) -> "FeatureNotEnabled":
        return cls(deserialize_xml(el), message, response=response)
