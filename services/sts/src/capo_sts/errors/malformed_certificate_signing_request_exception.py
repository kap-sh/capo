"""Generated from Smithy shape ``com.amazonaws.sts#MalformedCertificateSigningRequestException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_sts._protocol.xml import Element
from capo_sts.errors import ServiceError

if TYPE_CHECKING:
    import capo_sts.types.malformed_certificate_signing_request_message


class MalformedCertificateSigningRequestException_(TypedDict, closed=True):
    message: NotRequired[
        "capo_sts.types.malformed_certificate_signing_request_message.malformedCertificateSigningRequestMessage"
    ]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> MalformedCertificateSigningRequestException_:
    out: MalformedCertificateSigningRequestException_ = {}  # type: ignore[typeddict-item]
    child_message = el.find("message")
    if child_message is not None:
        out["message"] = str(child_message.text or "")
    return out


class MalformedCertificateSigningRequestException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.sts#MalformedCertificateSigningRequestException``."""

    code: str | None = "MalformedCertificateSigningRequestException"

    def __init__(
        self,
        data: MalformedCertificateSigningRequestException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="MalformedCertificateSigningRequestException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_query(
        cls, el: Element, message: str | None = None, *, response: zapros.Response
    ) -> "MalformedCertificateSigningRequestException":
        return cls(_deserialize_query(el), message, response=response)
