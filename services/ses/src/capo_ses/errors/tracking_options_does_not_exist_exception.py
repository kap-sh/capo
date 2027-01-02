"""Generated from Smithy shape ``com.amazonaws.ses#TrackingOptionsDoesNotExistException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_ses._protocol.xml import Element
from capo_ses.errors import ServiceError

if TYPE_CHECKING:
    import capo_ses.types.configuration_set_name
    import capo_ses.types.error_message


class TrackingOptionsDoesNotExistException_(TypedDict, closed=True):
    configuration_set_name: NotRequired[
        "capo_ses.types.configuration_set_name.ConfigurationSetName"
    ]
    """<p>Indicates that a TrackingOptions object does not exist in the specified configuration set.</p>"""
    message: NotRequired["capo_ses.types.error_message.ErrorMessage"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> TrackingOptionsDoesNotExistException_:
    out: TrackingOptionsDoesNotExistException_ = {}  # type: ignore[typeddict-item]
    child_configuration_set_name = el.find("ConfigurationSetName")
    if child_configuration_set_name is not None:
        out["configuration_set_name"] = str(child_configuration_set_name.text or "")
    child_message = el.find("message")
    if child_message is not None:
        out["message"] = str(child_message.text or "")
    return out


class TrackingOptionsDoesNotExistException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.ses#TrackingOptionsDoesNotExistException``."""

    code: str | None = "TrackingOptionsDoesNotExistException"

    def __init__(
        self,
        data: TrackingOptionsDoesNotExistException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="TrackingOptionsDoesNotExistException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_query(
        cls, el: Element, message: str | None = None, *, response: zapros.Response
    ) -> "TrackingOptionsDoesNotExistException":
        return cls(_deserialize_query(el), message, response=response)
