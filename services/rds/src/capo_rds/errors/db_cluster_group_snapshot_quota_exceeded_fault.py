"""Generated from Smithy shape ``com.amazonaws.rds#DBClusterGroupSnapshotQuotaExceededFault``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_rds._protocol.xml import Element
from capo_rds.errors import ServiceError

if TYPE_CHECKING:
    import capo_rds.types.exception_message


class DBClusterGroupSnapshotQuotaExceededFault_(TypedDict, closed=True):
    message: NotRequired["capo_rds.types.exception_message.ExceptionMessage"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DBClusterGroupSnapshotQuotaExceededFault_:
    out: DBClusterGroupSnapshotQuotaExceededFault_ = {}  # type: ignore[typeddict-item]
    child_message = el.find("message")
    if child_message is not None:
        out["message"] = str(child_message.text or "")
    return out


class DBClusterGroupSnapshotQuotaExceededFault(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.rds#DBClusterGroupSnapshotQuotaExceededFault``."""

    code: str | None = "DBClusterGroupSnapshotQuotaExceededFault"

    def __init__(
        self,
        data: DBClusterGroupSnapshotQuotaExceededFault_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="DBClusterGroupSnapshotQuotaExceededFault",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_query(
        cls, el: Element, message: str | None = None, *, response: zapros.Response
    ) -> "DBClusterGroupSnapshotQuotaExceededFault":
        return cls(_deserialize_query(el), message, response=response)
