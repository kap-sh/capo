"""Generated from Smithy shape ``com.amazonaws.ses#InvalidSnsTopicException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_ses._protocol.xml import Element
from capo_ses.errors import ServiceError

if TYPE_CHECKING:
    import capo_ses.types.amazon_resource_name
    import capo_ses.types.error_message


class InvalidSnsTopicException_(TypedDict, closed=True):
    topic: NotRequired["capo_ses.types.amazon_resource_name.AmazonResourceName"]
    """<p>Indicates that the topic does not exist.</p>"""
    message: NotRequired["capo_ses.types.error_message.ErrorMessage"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> InvalidSnsTopicException_:
    out: InvalidSnsTopicException_ = {}  # type: ignore[typeddict-item]
    child_topic = el.find("Topic")
    if child_topic is not None:
        out["topic"] = str(child_topic.text or "")
    child_message = el.find("message")
    if child_message is not None:
        out["message"] = str(child_message.text or "")
    return out


class InvalidSnsTopicException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.ses#InvalidSnsTopicException``."""

    code: str | None = "InvalidSnsTopicException"

    def __init__(
        self,
        data: InvalidSnsTopicException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="InvalidSnsTopicException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_query(
        cls, el: Element, message: str | None = None, *, response: zapros.Response
    ) -> "InvalidSnsTopicException":
        return cls(_deserialize_query(el), message, response=response)
