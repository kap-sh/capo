"""Generated from Smithy shape ``com.amazonaws.iam#DeleteConflictException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_iam._protocol.xml import Element
from capo_iam.errors import ServiceError

if TYPE_CHECKING:
    import capo_iam.types.delete_conflict_message


class DeleteConflictException_(TypedDict, closed=True):
    message: NotRequired["capo_iam.types.delete_conflict_message.deleteConflictMessage"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DeleteConflictException_:
    out: DeleteConflictException_ = {}  # type: ignore[typeddict-item]
    child_message = el.find("message")
    if child_message is not None:
        out["message"] = str(child_message.text or "")
    return out


class DeleteConflictException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.iam#DeleteConflictException``."""

    code: str | None = "DeleteConflictException"

    def __init__(
        self,
        data: DeleteConflictException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="DeleteConflictException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_query(
        cls, el: Element, message: str | None = None, *, response: zapros.Response
    ) -> "DeleteConflictException":
        return cls(_deserialize_query(el), message, response=response)
