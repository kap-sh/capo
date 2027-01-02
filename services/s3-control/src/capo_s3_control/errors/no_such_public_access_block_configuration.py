"""Generated from Smithy shape ``com.amazonaws.s3control#NoSuchPublicAccessBlockConfiguration``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_s3_control._protocol.xml import Element
from capo_s3_control.errors import ServiceError

if TYPE_CHECKING:
    import capo_s3_control.types.no_such_public_access_block_configuration_message


class NoSuchPublicAccessBlockConfiguration_(TypedDict, closed=True):
    message: NotRequired[
        "capo_s3_control.types.no_such_public_access_block_configuration_message.NoSuchPublicAccessBlockConfigurationMessage"
    ]


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> NoSuchPublicAccessBlockConfiguration_:
    out: NoSuchPublicAccessBlockConfiguration_ = {}  # type: ignore[typeddict-item]
    child_message = el.find("Message")
    if child_message is not None:
        out["message"] = str(child_message.text or "")
    return out


class NoSuchPublicAccessBlockConfiguration(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.s3control#NoSuchPublicAccessBlockConfiguration``."""

    code: str | None = "NoSuchPublicAccessBlockConfiguration"

    def __init__(
        self,
        data: NoSuchPublicAccessBlockConfiguration_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="NoSuchPublicAccessBlockConfiguration",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_xml(
        cls, el: Element, message: str | None = None, *, response: zapros.Response
    ) -> "NoSuchPublicAccessBlockConfiguration":
        return cls(_deserialize_xml(el), message, response=response)
