"""Generated from Smithy shape ``com.amazonaws.dynamodb#GlobalTable``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dynamodb.types.replica_list
    import capo_dynamodb.types.table_name


class GlobalTable(TypedDict, closed=True):
    global_table_name: NotRequired["capo_dynamodb.types.table_name.TableName"]
    """<p>The global table name.</p>"""
    replication_group: NotRequired["capo_dynamodb.types.replica_list.ReplicaList"]
    """<p>The Regions where the global table has replicas.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> GlobalTable:
    out: GlobalTable = {}  # type: ignore[typeddict-item]
    if data.get("GlobalTableName") is not None:
        out["global_table_name"] = data["GlobalTableName"]
    if data.get("ReplicationGroup") is not None:
        import capo_dynamodb.types.replica_list

        out["replication_group"] = (
            capo_dynamodb.types.replica_list._deserialize_aws_json_1_0(
                data["ReplicationGroup"]
            )
        )
    return out
