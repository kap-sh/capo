"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#ErrorDetails``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_database_migration_service.errors import (
    DeserializationError,
)
from capo_database_migration_service.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_database_migration_service.types.default_error_details


class ErrorDetailsDefaultErrorDetailsMember(TypedDict, closed=True):
    defaultErrorDetails: "capo_database_migration_service.types.default_error_details.DefaultErrorDetails"


ErrorDetails: TypeAlias = ErrorDetailsDefaultErrorDetailsMember | UnknownUnionMember


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ErrorDetails:
    if data.get("defaultErrorDetails") is not None:
        import capo_database_migration_service.types.default_error_details

        return {
            "defaultErrorDetails": capo_database_migration_service.types.default_error_details._deserialize_aws_json_1_1(
                data["defaultErrorDetails"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("ErrorDetails: no recognized variant key")
