"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancingv2#DuplicateTrustStoreNameException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_elastic_load_balancing_v2._protocol.xml import Element
from capo_elastic_load_balancing_v2.errors import ServiceError

if TYPE_CHECKING:
    import capo_elastic_load_balancing_v2.types.error_description


class DuplicateTrustStoreNameException_(TypedDict, closed=True):
    message: NotRequired[
        "capo_elastic_load_balancing_v2.types.error_description.ErrorDescription"
    ]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DuplicateTrustStoreNameException_:
    out: DuplicateTrustStoreNameException_ = {}  # type: ignore[typeddict-item]
    child_message = el.find("Message")
    if child_message is not None:
        out["message"] = str(child_message.text or "")
    return out


class DuplicateTrustStoreNameException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.elasticloadbalancingv2#DuplicateTrustStoreNameException``."""

    code: str | None = "DuplicateTrustStoreNameException"

    def __init__(
        self,
        data: DuplicateTrustStoreNameException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="DuplicateTrustStoreNameException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_query(
        cls, el: Element, message: str | None = None, *, response: zapros.Response
    ) -> "DuplicateTrustStoreNameException":
        return cls(_deserialize_query(el), message, response=response)
