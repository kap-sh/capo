"""Generated from Smithy shape ``com.amazonaws.rds#DataGroup``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.data_group_arn
    import capo_rds.types.data_group_identifier
    import capo_rds.types.data_group_name
    import capo_rds.types.data_group_status
    import capo_rds.types.db_cluster_identifier
    import capo_rds.types.encryption_context_map
    import capo_rds.types.kms_key_id_or_arn
    import capo_rds.types.storage_encryption_type
    import capo_rds.types.string
    import capo_rds.types.t_stamp
    import capo_rds.types.tag_list


class DataGroup(TypedDict, closed=True):
    db_cluster_identifier: NotRequired[
        "capo_rds.types.db_cluster_identifier.DBClusterIdentifier"
    ]
    """<p>The identifier of the DB cluster that contains the data group.</p>"""
    target_db_cluster_identifier: NotRequired[
        "capo_rds.types.db_cluster_identifier.DBClusterIdentifier"
    ]
    """<p>The identifier of the DB cluster that the data group is moving to. This value is returned only while a move is pending.</p>"""
    data_group_name: NotRequired["capo_rds.types.data_group_name.DataGroupName"]
    """<p>The name of the data group.</p>"""
    data_group_identifier: NotRequired[
        "capo_rds.types.data_group_identifier.DataGroupIdentifier"
    ]
    """<p>The identifier of the data group.</p>"""
    data_group_arn: NotRequired["capo_rds.types.data_group_arn.DataGroupArn"]
    """<p>The Amazon Resource Name (ARN) for the data group.</p>"""
    kms_key_id: NotRequired["capo_rds.types.kms_key_id_or_arn.KmsKeyIdOrArn"]
    """<p>The Amazon Web Services KMS key identifier for the key used to encrypt the data group.</p>"""
    additional_encryption_context: NotRequired[
        "capo_rds.types.encryption_context_map.EncryptionContextMap"
    ]
    """<p>The encryption context for the data group. For more information, see <a href="https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#encrypt_context">Encryption context</a> in the <i>Amazon Web Services Key Management Service Developer Guide</i>.</p>"""
    status: NotRequired["capo_rds.types.data_group_status.DataGroupStatus"]
    """<p>The status of the data group.</p> <p>Valid Values:</p> <ul> <li> <p> <code>creating</code> – Amazon RDS is creating the data group.</p> </li> <li> <p> <code>create-failed</code> – Amazon RDS couldn't create the data group. This status is final. Delete the data group and create it again.</p> </li> <li> <p> <code>active</code> – The data group is ready to use.</p> </li> <li> <p> <code>modifying</code> – Amazon RDS is modifying the data group.</p> </li> <li> <p> <code>preparing-for-move</code> – Amazon RDS is preparing to move the data group to the target DB cluster. Schema changes (DDL) are refused until the move ends or is canceled. You can run <code>cancel-move</code>.</p> </li> <li> <p> <code>ready-to-move</code> – The data group is ready to move. You can run <code>execute-move</code> or <code>cancel-move</code>.</p> </li> <li> <p> <code>move-in-progress</code> – Amazon RDS is moving the data group to the target DB cluster. Writes to the data group are refused. You can't cancel the move.</p> </li> <li> <p> <code>cancelling-move</code> – Amazon RDS is canceling the move.</p> </li> <li> <p> <code>restoring</code> – Amazon RDS is restoring the data group in a restored DB cluster. The data group becomes <code>active</code> after the DB cluster has an available writer DB instance.</p> </li> <li> <p> <code>inaccessible-encryption-credentials</code> – Amazon RDS can't access the KMS key for the data group. This status is final. Enabling the KMS key again doesn't recover the data group. You can delete the data group, or restore the DB cluster from a backup.</p> </li> <li> <p> <code>deleting</code> – Amazon RDS is deleting the data group.</p> </li> </ul>"""
    endpoint: NotRequired["capo_rds.types.string.String"]
    """<p>The writer endpoint of the data group. This value is returned only when the data group endpoint is enabled.</p>"""
    reader_endpoint: NotRequired["capo_rds.types.string.String"]
    """<p>The reader endpoint of the data group. This value is returned only when the data group endpoint is enabled.</p>"""
    hosted_zone_id: NotRequired["capo_rds.types.string.String"]
    """<p>The ID of the Amazon Route 53 hosted zone of the data group endpoint.</p>"""
    tag_list: NotRequired["capo_rds.types.tag_list.TagList"]
    """<p>The tags assigned to the data group.</p>"""
    data_group_create_time: NotRequired["capo_rds.types.t_stamp.TStamp"]
    """<p>The time when the data group was created, in Universal Coordinated Time (UTC).</p>"""
    storage_encryption_type: NotRequired[
        "capo_rds.types.storage_encryption_type.StorageEncryptionType"
    ]
    """<p>The type of encryption used to protect data at rest in the data group. Possible values:</p> <ul> <li> <p> <code>none</code> – The data group isn't encrypted.</p> </li> <li> <p> <code>sse-rds</code> – The data group is encrypted using an Amazon Web Services owned KMS key.</p> </li> <li> <p> <code>sse-kms</code> – The data group is encrypted using a customer managed KMS key or Amazon Web Services managed KMS key.</p> </li> </ul>"""


# --- awsQuery ser/de ---
def serialize_query(
    value: DataGroup, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "db_cluster_identifier" in value:
        pairs.append(
            (f"{key_prefix}DBClusterIdentifier", str(value["db_cluster_identifier"]))
        )
    if "target_db_cluster_identifier" in value:
        pairs.append(
            (
                f"{key_prefix}TargetDBClusterIdentifier",
                str(value["target_db_cluster_identifier"]),
            )
        )
    if "data_group_name" in value:
        pairs.append((f"{key_prefix}DataGroupName", str(value["data_group_name"])))
    if "data_group_identifier" in value:
        pairs.append(
            (f"{key_prefix}DataGroupIdentifier", str(value["data_group_identifier"]))
        )
    if "data_group_arn" in value:
        pairs.append((f"{key_prefix}DataGroupArn", str(value["data_group_arn"])))
    if "kms_key_id" in value:
        pairs.append((f"{key_prefix}KmsKeyId", str(value["kms_key_id"])))
    if "additional_encryption_context" in value:
        import capo_rds.types.encryption_context_map

        capo_rds.types.encryption_context_map.serialize_query(
            value["additional_encryption_context"],
            pairs,
            f"{key_prefix}AdditionalEncryptionContext",
        )
    if "status" in value:
        import capo_rds.types.data_group_status

        capo_rds.types.data_group_status.serialize_query(
            value["status"], pairs, f"{key_prefix}Status"
        )
    if "endpoint" in value:
        pairs.append((f"{key_prefix}Endpoint", str(value["endpoint"])))
    if "reader_endpoint" in value:
        pairs.append((f"{key_prefix}ReaderEndpoint", str(value["reader_endpoint"])))
    if "hosted_zone_id" in value:
        pairs.append((f"{key_prefix}HostedZoneId", str(value["hosted_zone_id"])))
    if "tag_list" in value:
        import capo_rds.types.tag_list

        capo_rds.types.tag_list.serialize_query(
            value["tag_list"], pairs, f"{key_prefix}TagList"
        )
    if "data_group_create_time" in value:
        import capo_rds.types.t_stamp

        capo_rds.types.t_stamp.serialize_query(
            value["data_group_create_time"], pairs, f"{key_prefix}DataGroupCreateTime"
        )
    if "storage_encryption_type" in value:
        import capo_rds.types.storage_encryption_type

        capo_rds.types.storage_encryption_type.serialize_query(
            value["storage_encryption_type"],
            pairs,
            f"{key_prefix}StorageEncryptionType",
        )


def deserialize_query(el: Element) -> DataGroup:
    out: DataGroup = {}  # type: ignore[typeddict-item]
    child_db_cluster_identifier = el.find("DBClusterIdentifier")
    if child_db_cluster_identifier is not None:
        out["db_cluster_identifier"] = str(child_db_cluster_identifier.text or "")
    child_target_db_cluster_identifier = el.find("TargetDBClusterIdentifier")
    if child_target_db_cluster_identifier is not None:
        out["target_db_cluster_identifier"] = str(
            child_target_db_cluster_identifier.text or ""
        )
    child_data_group_name = el.find("DataGroupName")
    if child_data_group_name is not None:
        out["data_group_name"] = str(child_data_group_name.text or "")
    child_data_group_identifier = el.find("DataGroupIdentifier")
    if child_data_group_identifier is not None:
        out["data_group_identifier"] = str(child_data_group_identifier.text or "")
    child_data_group_arn = el.find("DataGroupArn")
    if child_data_group_arn is not None:
        out["data_group_arn"] = str(child_data_group_arn.text or "")
    child_kms_key_id = el.find("KmsKeyId")
    if child_kms_key_id is not None:
        out["kms_key_id"] = str(child_kms_key_id.text or "")
    child_additional_encryption_context = el.find("AdditionalEncryptionContext")
    if child_additional_encryption_context is not None:
        import capo_rds.types.encryption_context_map

        out["additional_encryption_context"] = (
            capo_rds.types.encryption_context_map.deserialize_query(
                child_additional_encryption_context
            )
        )
    child_status = el.find("Status")
    if child_status is not None:
        import capo_rds.types.data_group_status

        out["status"] = capo_rds.types.data_group_status.deserialize_query(child_status)
    child_endpoint = el.find("Endpoint")
    if child_endpoint is not None:
        out["endpoint"] = str(child_endpoint.text or "")
    child_reader_endpoint = el.find("ReaderEndpoint")
    if child_reader_endpoint is not None:
        out["reader_endpoint"] = str(child_reader_endpoint.text or "")
    child_hosted_zone_id = el.find("HostedZoneId")
    if child_hosted_zone_id is not None:
        out["hosted_zone_id"] = str(child_hosted_zone_id.text or "")
    child_tag_list = el.find("TagList")
    if child_tag_list is not None:
        import capo_rds.types.tag_list

        out["tag_list"] = capo_rds.types.tag_list.deserialize_query(child_tag_list)
    child_data_group_create_time = el.find("DataGroupCreateTime")
    if child_data_group_create_time is not None:
        import capo_rds.types.t_stamp

        out["data_group_create_time"] = capo_rds.types.t_stamp.deserialize_query(
            child_data_group_create_time
        )
    child_storage_encryption_type = el.find("StorageEncryptionType")
    if child_storage_encryption_type is not None:
        import capo_rds.types.storage_encryption_type

        out["storage_encryption_type"] = (
            capo_rds.types.storage_encryption_type.deserialize_query(
                child_storage_encryption_type
            )
        )
    return out
