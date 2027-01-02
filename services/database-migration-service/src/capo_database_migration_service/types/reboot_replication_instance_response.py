"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#RebootReplicationInstanceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_database_migration_service.types.replication_instance


class RebootReplicationInstanceResponse(TypedDict, closed=True):
    replication_instance: NotRequired[
        "capo_database_migration_service.types.replication_instance.ReplicationInstance"
    ]
    """<p>The replication instance that is being rebooted. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> RebootReplicationInstanceResponse:
    out: RebootReplicationInstanceResponse = {}  # type: ignore[typeddict-item]
    if data.get("ReplicationInstance") is not None:
        import capo_database_migration_service.types.replication_instance

        out["replication_instance"] = (
            capo_database_migration_service.types.replication_instance._deserialize_aws_json_1_1(
                data["ReplicationInstance"]
            )
        )
    return out
