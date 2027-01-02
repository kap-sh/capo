"""Generated from Smithy shape ``com.amazonaws.iam#EntityTemporarilyUnmodifiableException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_iam._protocol.xml import Element
from capo_iam.errors import ServiceError

if TYPE_CHECKING:
    import capo_iam.types.entity_temporarily_unmodifiable_message


class EntityTemporarilyUnmodifiableException_(TypedDict, closed=True):
    message: NotRequired[
        "capo_iam.types.entity_temporarily_unmodifiable_message.entityTemporarilyUnmodifiableMessage"
    ]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> EntityTemporarilyUnmodifiableException_:
    out: EntityTemporarilyUnmodifiableException_ = {}  # type: ignore[typeddict-item]
    child_message = el.find("message")
    if child_message is not None:
        out["message"] = str(child_message.text or "")
    return out


class EntityTemporarilyUnmodifiableException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.iam#EntityTemporarilyUnmodifiableException``."""

    code: str | None = "EntityTemporarilyUnmodifiableException"

    def __init__(
        self,
        data: EntityTemporarilyUnmodifiableException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="EntityTemporarilyUnmodifiableException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_query(
        cls, el: Element, message: str | None = None, *, response: zapros.Response
    ) -> "EntityTemporarilyUnmodifiableException":
        return cls(_deserialize_query(el), message, response=response)
