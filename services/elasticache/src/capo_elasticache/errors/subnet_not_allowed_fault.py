"""Generated from Smithy shape ``com.amazonaws.elasticache#SubnetNotAllowedFault``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_elasticache._protocol.xml import Element
from capo_elasticache.errors import ServiceError

if TYPE_CHECKING:
    import capo_elasticache.types.exception_message


class SubnetNotAllowedFault_(TypedDict, closed=True):
    message: NotRequired["capo_elasticache.types.exception_message.ExceptionMessage"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> SubnetNotAllowedFault_:
    out: SubnetNotAllowedFault_ = {}  # type: ignore[typeddict-item]
    child_message = el.find("message")
    if child_message is not None:
        out["message"] = str(child_message.text or "")
    return out


class SubnetNotAllowedFault(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.elasticache#SubnetNotAllowedFault``."""

    code: str | None = "SubnetNotAllowedFault"

    def __init__(
        self,
        data: SubnetNotAllowedFault_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="SubnetNotAllowedFault",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_query(
        cls, el: Element, message: str | None = None, *, response: zapros.Response
    ) -> "SubnetNotAllowedFault":
        return cls(_deserialize_query(el), message, response=response)
