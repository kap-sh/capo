"""Generated from Smithy shape ``com.amazonaws.elasticbeanstalk#ResourceTypeNotSupportedException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_elastic_beanstalk._protocol.xml import Element
from capo_elastic_beanstalk.errors import ServiceError

if TYPE_CHECKING:
    import capo_elastic_beanstalk.types.exception_message


class ResourceTypeNotSupportedException_(TypedDict, closed=True):
    message: NotRequired[
        "capo_elastic_beanstalk.types.exception_message.ExceptionMessage"
    ]
    """<p>The exception error message.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> ResourceTypeNotSupportedException_:
    out: ResourceTypeNotSupportedException_ = {}  # type: ignore[typeddict-item]
    child_message = el.find("message")
    if child_message is not None:
        out["message"] = str(child_message.text or "")
    return out


class ResourceTypeNotSupportedException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.elasticbeanstalk#ResourceTypeNotSupportedException``."""

    code: str | None = "ResourceTypeNotSupportedException"

    def __init__(
        self,
        data: ResourceTypeNotSupportedException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="ResourceTypeNotSupportedException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_query(
        cls, el: Element, message: str | None = None, *, response: zapros.Response
    ) -> "ResourceTypeNotSupportedException":
        return cls(_deserialize_query(el), message, response=response)
