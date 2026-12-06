"""Generated from Smithy shape ``com.amazonaws.rds#DataGroupRestoreWindow``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.data_group_identifier
    import capo_rds.types.db_cluster_automated_backups_arn
    import capo_rds.types.encryption_context_map
    import capo_rds.types.kms_key_arn
    import capo_rds.types.restore_window
    import capo_rds.types.storage_encryption_type


class DataGroupRestoreWindow(TypedDict, closed=True):
    data_group_identifier: NotRequired[
        "capo_rds.types.data_group_identifier.DataGroupIdentifier"
    ]
    """<p>The identifier of the data group.</p>"""
    db_cluster_automated_backups_arn: NotRequired[
        "capo_rds.types.db_cluster_automated_backups_arn.DBClusterAutomatedBackupsArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the automated backup that contains the data group.</p>"""
    kms_key_id: NotRequired["capo_rds.types.kms_key_arn.KmsKeyArn"]
    """<p>The Amazon Web Services KMS key ARN for the key used to encrypt the data group.</p>"""
    storage_encryption_type: NotRequired[
        "capo_rds.types.storage_encryption_type.StorageEncryptionType"
    ]
    """<p>The type of encryption used to protect data at rest in the data group. Possible values:</p> <ul> <li> <p> <code>none</code> – The data group isn't encrypted.</p> </li> <li> <p> <code>sse-rds</code> – The data group is encrypted using an Amazon Web Services owned KMS key.</p> </li> <li> <p> <code>sse-kms</code> – The data group is encrypted using a customer managed KMS key or Amazon Web Services managed KMS key.</p> </li> </ul>"""
    additional_encryption_context: NotRequired[
        "capo_rds.types.encryption_context_map.EncryptionContextMap"
    ]
    """<p>The encryption context for the data group.</p>"""
    restore_window: NotRequired["capo_rds.types.restore_window.RestoreWindow"]
    """<p>The earliest and latest times to which you can restore the data group from the automated backup.</p>"""


# --- awsQuery ser/de ---
def serialize_query(
    value: DataGroupRestoreWindow, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "data_group_identifier" in value:
        pairs.append(
            (f"{key_prefix}DataGroupIdentifier", str(value["data_group_identifier"]))
        )
    if "db_cluster_automated_backups_arn" in value:
        pairs.append(
            (
                f"{key_prefix}DBClusterAutomatedBackupsArn",
                str(value["db_cluster_automated_backups_arn"]),
            )
        )
    if "kms_key_id" in value:
        pairs.append((f"{key_prefix}KmsKeyId", str(value["kms_key_id"])))
    if "storage_encryption_type" in value:
        import capo_rds.types.storage_encryption_type

        capo_rds.types.storage_encryption_type.serialize_query(
            value["storage_encryption_type"],
            pairs,
            f"{key_prefix}StorageEncryptionType",
        )
    if "additional_encryption_context" in value:
        import capo_rds.types.encryption_context_map

        capo_rds.types.encryption_context_map.serialize_query(
            value["additional_encryption_context"],
            pairs,
            f"{key_prefix}AdditionalEncryptionContext",
        )
    if "restore_window" in value:
        import capo_rds.types.restore_window

        capo_rds.types.restore_window.serialize_query(
            value["restore_window"], pairs, f"{key_prefix}RestoreWindow"
        )


def deserialize_query(el: Element) -> DataGroupRestoreWindow:
    out: DataGroupRestoreWindow = {}  # type: ignore[typeddict-item]
    child_data_group_identifier = el.find("DataGroupIdentifier")
    if child_data_group_identifier is not None:
        out["data_group_identifier"] = str(child_data_group_identifier.text or "")
    child_db_cluster_automated_backups_arn = el.find("DBClusterAutomatedBackupsArn")
    if child_db_cluster_automated_backups_arn is not None:
        out["db_cluster_automated_backups_arn"] = str(
            child_db_cluster_automated_backups_arn.text or ""
        )
    child_kms_key_id = el.find("KmsKeyId")
    if child_kms_key_id is not None:
        out["kms_key_id"] = str(child_kms_key_id.text or "")
    child_storage_encryption_type = el.find("StorageEncryptionType")
    if child_storage_encryption_type is not None:
        import capo_rds.types.storage_encryption_type

        out["storage_encryption_type"] = (
            capo_rds.types.storage_encryption_type.deserialize_query(
                child_storage_encryption_type
            )
        )
    child_additional_encryption_context = el.find("AdditionalEncryptionContext")
    if child_additional_encryption_context is not None:
        import capo_rds.types.encryption_context_map

        out["additional_encryption_context"] = (
            capo_rds.types.encryption_context_map.deserialize_query(
                child_additional_encryption_context
            )
        )
    child_restore_window = el.find("RestoreWindow")
    if child_restore_window is not None:
        import capo_rds.types.restore_window

        out["restore_window"] = capo_rds.types.restore_window.deserialize_query(
            child_restore_window
        )
    return out
