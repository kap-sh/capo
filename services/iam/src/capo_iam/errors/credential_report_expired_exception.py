"""Generated from Smithy shape ``com.amazonaws.iam#CredentialReportExpiredException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_iam._protocol.xml import Element
from capo_iam.errors import ServiceError

if TYPE_CHECKING:
    import capo_iam.types.credential_report_expired_exception_message


class CredentialReportExpiredException_(TypedDict, closed=True):
    message: NotRequired[
        "capo_iam.types.credential_report_expired_exception_message.credentialReportExpiredExceptionMessage"
    ]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> CredentialReportExpiredException_:
    out: CredentialReportExpiredException_ = {}  # type: ignore[typeddict-item]
    child_message = el.find("message")
    if child_message is not None:
        out["message"] = str(child_message.text or "")
    return out


class CredentialReportExpiredException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.iam#CredentialReportExpiredException``."""

    code: str | None = "CredentialReportExpiredException"

    def __init__(
        self,
        data: CredentialReportExpiredException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="CredentialReportExpiredException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_query(
        cls, el: Element, message: str | None = None, *, response: zapros.Response
    ) -> "CredentialReportExpiredException":
        return cls(_deserialize_query(el), message, response=response)
