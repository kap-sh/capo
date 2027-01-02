"""Generated from Smithy shape ``com.amazonaws.sns#StaleTagException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_sns._protocol.xml import Element
from capo_sns.errors import ServiceError

if TYPE_CHECKING:
    import capo_sns.types.string


class StaleTagException_(TypedDict, closed=True):
    message: NotRequired["capo_sns.types.string.String"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> StaleTagException_:
    out: StaleTagException_ = {}  # type: ignore[typeddict-item]
    child_message = el.find("message")
    if child_message is not None:
        out["message"] = str(child_message.text or "")
    return out


class StaleTagException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.sns#StaleTagException``."""

    code: str | None = "StaleTagException"

    def __init__(
        self,
        data: StaleTagException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="StaleTagException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_query(
        cls, el: Element, message: str | None = None, *, response: zapros.Response
    ) -> "StaleTagException":
        return cls(_deserialize_query(el), message, response=response)
