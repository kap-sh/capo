"""Generated from Smithy shape ``com.amazonaws.s3#EncryptionTypeMismatch``."""

import zapros
from typing_extensions import TypedDict

from capo_s3._protocol.xml import Element
from capo_s3.errors import ServiceError


class EncryptionTypeMismatch_(TypedDict, closed=True):
    pass


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> EncryptionTypeMismatch_:
    out: EncryptionTypeMismatch_ = {}  # type: ignore[typeddict-item]
    return out


class EncryptionTypeMismatch(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.s3#EncryptionTypeMismatch``."""

    code: str | None = "EncryptionTypeMismatch"

    def __init__(
        self,
        data: EncryptionTypeMismatch_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="EncryptionTypeMismatch",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_xml(
        cls, el: Element, message: str | None = None, *, response: zapros.Response
    ) -> "EncryptionTypeMismatch":
        return cls(_deserialize_xml(el), message, response=response)
