"""Generated from Smithy shape ``com.amazonaws.iam#KeyPairMismatchException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_iam._protocol.xml import Element
from capo_iam.errors import ServiceError

if TYPE_CHECKING:
    import capo_iam.types.key_pair_mismatch_message


class KeyPairMismatchException_(TypedDict, closed=True):
    message: NotRequired[
        "capo_iam.types.key_pair_mismatch_message.keyPairMismatchMessage"
    ]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> KeyPairMismatchException_:
    out: KeyPairMismatchException_ = {}  # type: ignore[typeddict-item]
    child_message = el.find("message")
    if child_message is not None:
        out["message"] = str(child_message.text or "")
    return out


class KeyPairMismatchException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.iam#KeyPairMismatchException``."""

    code: str | None = "KeyPairMismatchException"

    def __init__(
        self,
        data: KeyPairMismatchException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="KeyPairMismatchException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_query(
        cls, el: Element, message: str | None = None, *, response: zapros.Response
    ) -> "KeyPairMismatchException":
        return cls(_deserialize_query(el), message, response=response)
