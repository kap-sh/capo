"""Generated from Smithy shape ``com.amazonaws.iam#MalformedCertificateException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_iam._protocol.xml import Element
from capo_iam.errors import ServiceError

if TYPE_CHECKING:
    import capo_iam.types.malformed_certificate_message


class MalformedCertificateException_(TypedDict, closed=True):
    message: NotRequired[
        "capo_iam.types.malformed_certificate_message.malformedCertificateMessage"
    ]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> MalformedCertificateException_:
    out: MalformedCertificateException_ = {}  # type: ignore[typeddict-item]
    child_message = el.find("message")
    if child_message is not None:
        out["message"] = str(child_message.text or "")
    return out


class MalformedCertificateException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.iam#MalformedCertificateException``."""

    code: str | None = "MalformedCertificateException"

    def __init__(
        self,
        data: MalformedCertificateException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="MalformedCertificateException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_query(
        cls, el: Element, message: str | None = None, *, response: zapros.Response
    ) -> "MalformedCertificateException":
        return cls(_deserialize_query(el), message, response=response)
