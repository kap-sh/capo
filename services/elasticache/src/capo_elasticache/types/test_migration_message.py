"""Generated from Smithy shape ``com.amazonaws.elasticache#TestMigrationMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elasticache.types.customer_node_endpoint_list
    import capo_elasticache.types.string


class TestMigrationMessage(TypedDict, closed=True):
    replication_group_id: NotRequired["capo_elasticache.types.string.String"]
    """<p> The ID of the replication group to which data is to be migrated. </p>"""
    customer_node_endpoint_list: NotRequired[
        "capo_elasticache.types.customer_node_endpoint_list.CustomerNodeEndpointList"
    ]
    """<p> List of endpoints from which data should be migrated. List should have only one element. </p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: TestMigrationMessage, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "replication_group_id" in value:
        pairs.append(
            (f"{key_prefix}ReplicationGroupId", str(value["replication_group_id"]))
        )
    if "customer_node_endpoint_list" in value:
        import capo_elasticache.types.customer_node_endpoint_list

        capo_elasticache.types.customer_node_endpoint_list._serialize_query(
            value["customer_node_endpoint_list"],
            pairs,
            f"{key_prefix}CustomerNodeEndpointList",
        )
