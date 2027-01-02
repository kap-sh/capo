"""Generated from Smithy shape ``com.amazonaws.redshift#ClusterSnapshotAlreadyExistsFault``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_redshift._protocol.xml import Element
from capo_redshift.errors import ServiceError

if TYPE_CHECKING:
    import capo_redshift.types.exception_message


class ClusterSnapshotAlreadyExistsFault_(TypedDict, closed=True):
    message: NotRequired["capo_redshift.types.exception_message.ExceptionMessage"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> ClusterSnapshotAlreadyExistsFault_:
    out: ClusterSnapshotAlreadyExistsFault_ = {}  # type: ignore[typeddict-item]
    child_message = el.find("message")
    if child_message is not None:
        out["message"] = str(child_message.text or "")
    return out


class ClusterSnapshotAlreadyExistsFault(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.redshift#ClusterSnapshotAlreadyExistsFault``."""

    code: str | None = "ClusterSnapshotAlreadyExistsFault"

    def __init__(
        self,
        data: ClusterSnapshotAlreadyExistsFault_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="ClusterSnapshotAlreadyExistsFault",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_query(
        cls, el: Element, message: str | None = None, *, response: zapros.Response
    ) -> "ClusterSnapshotAlreadyExistsFault":
        return cls(_deserialize_query(el), message, response=response)
