"""Generated from Smithy shape ``com.amazonaws.rds#DBClusterSnapshotDataGroup``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.data_group_identifier
    import capo_rds.types.data_group_name
    import capo_rds.types.db_cluster_identifier
    import capo_rds.types.encryption_context_map
    import capo_rds.types.kms_key_arn
    import capo_rds.types.storage_encryption_type
    import capo_rds.types.string
    import capo_rds.types.t_stamp


class DBClusterSnapshotDataGroup(TypedDict, closed=True):
    db_cluster_snapshot_identifier: NotRequired["capo_rds.types.string.String"]
    """<p>The identifier of the DB cluster snapshot.</p>"""
    db_cluster_identifier: NotRequired[
        "capo_rds.types.db_cluster_identifier.DBClusterIdentifier"
    ]
    """<p>The identifier of the DB cluster that the snapshot was created from.</p>"""
    data_group_name: NotRequired["capo_rds.types.data_group_name.DataGroupName"]
    """<p>The name of the data group.</p>"""
    data_group_identifier: NotRequired[
        "capo_rds.types.data_group_identifier.DataGroupIdentifier"
    ]
    """<p>The identifier of the data group.</p>"""
    db_cluster_snapshot_create_time: NotRequired["capo_rds.types.t_stamp.TStamp"]
    """<p>The time when the DB cluster snapshot was created, in Universal Coordinated Time (UTC).</p>"""
    kms_key_id: NotRequired["capo_rds.types.kms_key_arn.KmsKeyArn"]
    """<p>The Amazon Web Services KMS key ARN for the key used to encrypt the data group.</p>"""
    additional_encryption_context: NotRequired[
        "capo_rds.types.encryption_context_map.EncryptionContextMap"
    ]
    """<p>The encryption context for the data group.</p>"""
    storage_encryption_type: NotRequired[
        "capo_rds.types.storage_encryption_type.StorageEncryptionType"
    ]
    """<p>The type of encryption used to protect data at rest in the data group. Possible values:</p> <ul> <li> <p> <code>none</code> – The data group isn't encrypted.</p> </li> <li> <p> <code>sse-rds</code> – The data group is encrypted using an Amazon Web Services owned KMS key.</p> </li> <li> <p> <code>sse-kms</code> – The data group is encrypted using a customer managed KMS key or Amazon Web Services managed KMS key.</p> </li> </ul>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DBClusterSnapshotDataGroup:
    out: DBClusterSnapshotDataGroup = {}  # type: ignore[typeddict-item]
    child_db_cluster_snapshot_identifier = el.find("DBClusterSnapshotIdentifier")
    if child_db_cluster_snapshot_identifier is not None:
        out["db_cluster_snapshot_identifier"] = str(
            child_db_cluster_snapshot_identifier.text or ""
        )
    child_db_cluster_identifier = el.find("DBClusterIdentifier")
    if child_db_cluster_identifier is not None:
        out["db_cluster_identifier"] = str(child_db_cluster_identifier.text or "")
    child_data_group_name = el.find("DataGroupName")
    if child_data_group_name is not None:
        out["data_group_name"] = str(child_data_group_name.text or "")
    child_data_group_identifier = el.find("DataGroupIdentifier")
    if child_data_group_identifier is not None:
        out["data_group_identifier"] = str(child_data_group_identifier.text or "")
    child_db_cluster_snapshot_create_time = el.find("DBClusterSnapshotCreateTime")
    if child_db_cluster_snapshot_create_time is not None:
        import capo_rds.types.t_stamp

        out["db_cluster_snapshot_create_time"] = (
            capo_rds.types.t_stamp._deserialize_query(
                child_db_cluster_snapshot_create_time
            )
        )
    child_kms_key_id = el.find("KmsKeyId")
    if child_kms_key_id is not None:
        out["kms_key_id"] = str(child_kms_key_id.text or "")
    child_additional_encryption_context = el.find("AdditionalEncryptionContext")
    if child_additional_encryption_context is not None:
        import capo_rds.types.encryption_context_map

        out["additional_encryption_context"] = (
            capo_rds.types.encryption_context_map._deserialize_query(
                child_additional_encryption_context
            )
        )
    child_storage_encryption_type = el.find("StorageEncryptionType")
    if child_storage_encryption_type is not None:
        import capo_rds.types.storage_encryption_type

        out["storage_encryption_type"] = (
            capo_rds.types.storage_encryption_type._deserialize_query(
                child_storage_encryption_type
            )
        )
    return out
