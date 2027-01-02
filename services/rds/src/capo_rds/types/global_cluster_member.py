"""Generated from Smithy shape ``com.amazonaws.rds#GlobalClusterMember``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.boolean
    import capo_rds.types.global_cluster_member_synchronization_status
    import capo_rds.types.readers_arn_list
    import capo_rds.types.string
    import capo_rds.types.write_forwarding_status


class GlobalClusterMember(TypedDict, closed=True):
    db_cluster_arn: NotRequired["capo_rds.types.string.String"]
    """<p>The Amazon Resource Name (ARN) for each Aurora DB cluster in the global cluster.</p>"""
    readers: NotRequired["capo_rds.types.readers_arn_list.ReadersArnList"]
    """<p>The Amazon Resource Name (ARN) for each read-only secondary cluster associated with the global cluster.</p>"""
    is_writer: NotRequired["capo_rds.types.boolean.Boolean"]
    """<p>Indicates whether the Aurora DB cluster is the primary cluster (that is, has read-write capability) for the global cluster with which it is associated.</p>"""
    global_write_forwarding_status: NotRequired[
        "capo_rds.types.write_forwarding_status.WriteForwardingStatus"
    ]
    """<p>The status of write forwarding for a secondary cluster in the global cluster.</p>"""
    synchronization_status: NotRequired[
        "capo_rds.types.global_cluster_member_synchronization_status.GlobalClusterMemberSynchronizationStatus"
    ]
    """<p>The status of synchronization of each Aurora DB cluster in the global cluster.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> GlobalClusterMember:
    out: GlobalClusterMember = {}  # type: ignore[typeddict-item]
    child_db_cluster_arn = el.find("DBClusterArn")
    if child_db_cluster_arn is not None:
        out["db_cluster_arn"] = str(child_db_cluster_arn.text or "")
    child_readers = el.find("Readers")
    if child_readers is not None:
        import capo_rds.types.readers_arn_list

        out["readers"] = capo_rds.types.readers_arn_list._deserialize_query(
            child_readers
        )
    child_is_writer = el.find("IsWriter")
    if child_is_writer is not None:
        out["is_writer"] = (child_is_writer.text or "").lower() == "true"
    child_global_write_forwarding_status = el.find("GlobalWriteForwardingStatus")
    if child_global_write_forwarding_status is not None:
        import capo_rds.types.write_forwarding_status

        out["global_write_forwarding_status"] = (
            capo_rds.types.write_forwarding_status._deserialize_query(
                child_global_write_forwarding_status
            )
        )
    child_synchronization_status = el.find("SynchronizationStatus")
    if child_synchronization_status is not None:
        import capo_rds.types.global_cluster_member_synchronization_status

        out["synchronization_status"] = (
            capo_rds.types.global_cluster_member_synchronization_status._deserialize_query(
                child_synchronization_status
            )
        )
    return out
