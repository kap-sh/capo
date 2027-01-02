"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#DeleteConnectionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_database_migration_service.types.connection


class DeleteConnectionResponse(TypedDict, closed=True):
    connection: NotRequired[
        "capo_database_migration_service.types.connection.Connection"
    ]
    """<p>The connection that is being deleted.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DeleteConnectionResponse:
    out: DeleteConnectionResponse = {}  # type: ignore[typeddict-item]
    if data.get("Connection") is not None:
        import capo_database_migration_service.types.connection

        out["connection"] = (
            capo_database_migration_service.types.connection._deserialize_aws_json_1_1(
                data["Connection"]
            )
        )
    return out
