"""Generated from Smithy shape ``com.amazonaws.kafka#GroupSubscribedToTopicException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_kafka.errors import ServiceError

if TYPE_CHECKING:
    import capo_kafka.types.__string


class GroupSubscribedToTopicException_(TypedDict, closed=True):
    invalid_parameter: NotRequired["capo_kafka.types.__string.__string"]
    """<p>The parameter that caused the error.</p>"""
    message: NotRequired["capo_kafka.types.__string.__string"]
    """<p>The description of the error.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GroupSubscribedToTopicException_:
    out: GroupSubscribedToTopicException_ = {}  # type: ignore[typeddict-item]
    if data.get("invalidParameter") is not None:
        out["invalid_parameter"] = data["invalidParameter"]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out


class GroupSubscribedToTopicException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.kafka#GroupSubscribedToTopicException``."""

    code: str | None = "GroupSubscribedToTopicException"

    def __init__(
        self,
        data: GroupSubscribedToTopicException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="GroupSubscribedToTopicException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_json(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "GroupSubscribedToTopicException":
        return cls(_deserialize_json(data), message, response=response)
