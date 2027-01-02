"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#InsufficientResourceCapacityFault``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_database_migration_service.errors import ServiceError

if TYPE_CHECKING:
    import capo_database_migration_service.types.exception_message


class InsufficientResourceCapacityFault_(TypedDict, closed=True):
    message: NotRequired[
        "capo_database_migration_service.types.exception_message.ExceptionMessage"
    ]
    """<p></p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> InsufficientResourceCapacityFault_:
    out: InsufficientResourceCapacityFault_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out


class InsufficientResourceCapacityFault(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.databasemigrationservice#InsufficientResourceCapacityFault``."""

    code: str | None = "InsufficientResourceCapacityFault"

    def __init__(
        self,
        data: InsufficientResourceCapacityFault_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="InsufficientResourceCapacityFault",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_aws_json_1_1(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "InsufficientResourceCapacityFault":
        return cls(_deserialize_aws_json_1_1(data), message, response=response)
