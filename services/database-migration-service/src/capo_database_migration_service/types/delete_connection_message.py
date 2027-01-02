"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#DeleteConnectionMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_database_migration_service.types.string


class DeleteConnectionMessage(TypedDict, closed=True):
    endpoint_arn: "capo_database_migration_service.types.string.String"
    """<p>The Amazon Resource Name (ARN) string that uniquely identifies the endpoint.</p>"""
    replication_instance_arn: "capo_database_migration_service.types.string.String"
    """<p>The Amazon Resource Name (ARN) of the replication instance.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeleteConnectionMessage) -> dict:
    out: dict = {}
    out["EndpointArn"] = value["endpoint_arn"]
    out["ReplicationInstanceArn"] = value["replication_instance_arn"]
    return out
