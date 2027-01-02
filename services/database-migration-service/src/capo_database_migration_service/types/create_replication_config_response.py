"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#CreateReplicationConfigResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_database_migration_service.types.replication_config


class CreateReplicationConfigResponse(TypedDict, closed=True):
    replication_config: NotRequired[
        "capo_database_migration_service.types.replication_config.ReplicationConfig"
    ]
    """<p>Configuration parameters returned from the DMS Serverless replication after it is created.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateReplicationConfigResponse:
    out: CreateReplicationConfigResponse = {}  # type: ignore[typeddict-item]
    if data.get("ReplicationConfig") is not None:
        import capo_database_migration_service.types.replication_config

        out["replication_config"] = (
            capo_database_migration_service.types.replication_config._deserialize_aws_json_1_1(
                data["ReplicationConfig"]
            )
        )
    return out
