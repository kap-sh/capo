"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#CreateReplicationSubnetGroupResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_database_migration_service.types.replication_subnet_group


class CreateReplicationSubnetGroupResponse(TypedDict, closed=True):
    replication_subnet_group: NotRequired[
        "capo_database_migration_service.types.replication_subnet_group.ReplicationSubnetGroup"
    ]
    """<p>The replication subnet group that was created.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateReplicationSubnetGroupResponse:
    out: CreateReplicationSubnetGroupResponse = {}  # type: ignore[typeddict-item]
    if data.get("ReplicationSubnetGroup") is not None:
        import capo_database_migration_service.types.replication_subnet_group

        out["replication_subnet_group"] = (
            capo_database_migration_service.types.replication_subnet_group._deserialize_aws_json_1_1(
                data["ReplicationSubnetGroup"]
            )
        )
    return out
