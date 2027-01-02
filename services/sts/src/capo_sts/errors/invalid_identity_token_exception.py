"""Generated from Smithy shape ``com.amazonaws.sts#InvalidIdentityTokenException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_sts._protocol.xml import Element
from capo_sts.errors import ServiceError

if TYPE_CHECKING:
    import capo_sts.types.invalid_identity_token_message


class InvalidIdentityTokenException_(TypedDict, closed=True):
    message: NotRequired[
        "capo_sts.types.invalid_identity_token_message.invalidIdentityTokenMessage"
    ]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> InvalidIdentityTokenException_:
    out: InvalidIdentityTokenException_ = {}  # type: ignore[typeddict-item]
    child_message = el.find("message")
    if child_message is not None:
        out["message"] = str(child_message.text or "")
    return out


class InvalidIdentityTokenException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.sts#InvalidIdentityTokenException``."""

    code: str | None = "InvalidIdentityTokenException"

    def __init__(
        self,
        data: InvalidIdentityTokenException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="InvalidIdentityTokenException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_query(
        cls, el: Element, message: str | None = None, *, response: zapros.Response
    ) -> "InvalidIdentityTokenException":
        return cls(_deserialize_query(el), message, response=response)
