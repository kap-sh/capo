"""Generated from Smithy shape ``com.amazonaws.rds#DBClusterGroupAutomatedBackupMember``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.boolean_optional
    import capo_rds.types.db_cluster_identifier
    import capo_rds.types.db_cluster_resource_id
    import capo_rds.types.engine_version
    import capo_rds.types.kms_key_id_or_arn
    import capo_rds.types.membership_interval
    import capo_rds.types.storage_encryption_type


class DBClusterGroupAutomatedBackupMember(TypedDict, closed=True):
    db_cluster_identifier: NotRequired[
        "capo_rds.types.db_cluster_identifier.DBClusterIdentifier"
    ]
    """<p>The identifier of the DB cluster.</p>"""
    db_cluster_resource_id: NotRequired[
        "capo_rds.types.db_cluster_resource_id.DBClusterResourceId"
    ]
    """<p>The resource ID of the DB cluster.</p>"""
    kms_key_id: NotRequired["capo_rds.types.kms_key_id_or_arn.KmsKeyIdOrArn"]
    """<p>The Amazon Web Services Key Management Service (Amazon Web Services KMS) key identifier for the encrypted DB cluster.</p>"""
    storage_encryption_type: NotRequired[
        "capo_rds.types.storage_encryption_type.StorageEncryptionType"
    ]
    """<p>The type of encryption used to protect the storage of the DB cluster.</p>"""
    enable_iam_database_authentication: NotRequired[
        "capo_rds.types.boolean_optional.BooleanOptional"
    ]
    """<p>Specifies whether mapping of Identity and Access Management (IAM) accounts to database accounts is enabled for the DB cluster.</p>"""
    engine_version: NotRequired["capo_rds.types.engine_version.EngineVersion"]
    """<p>The engine version of the DB cluster.</p>"""
    membership_interval: NotRequired[
        "capo_rds.types.membership_interval.MembershipInterval"
    ]
    """<p>The time interval during which the DB cluster was a member of the DB cluster group.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DBClusterGroupAutomatedBackupMember:
    out: DBClusterGroupAutomatedBackupMember = {}  # type: ignore[typeddict-item]
    child_db_cluster_identifier = el.find("DBClusterIdentifier")
    if child_db_cluster_identifier is not None:
        out["db_cluster_identifier"] = str(child_db_cluster_identifier.text or "")
    child_db_cluster_resource_id = el.find("DBClusterResourceId")
    if child_db_cluster_resource_id is not None:
        out["db_cluster_resource_id"] = str(child_db_cluster_resource_id.text or "")
    child_kms_key_id = el.find("KmsKeyId")
    if child_kms_key_id is not None:
        out["kms_key_id"] = str(child_kms_key_id.text or "")
    child_storage_encryption_type = el.find("StorageEncryptionType")
    if child_storage_encryption_type is not None:
        import capo_rds.types.storage_encryption_type

        out["storage_encryption_type"] = (
            capo_rds.types.storage_encryption_type._deserialize_query(
                child_storage_encryption_type
            )
        )
    child_enable_iam_database_authentication = el.find(
        "EnableIAMDatabaseAuthentication"
    )
    if child_enable_iam_database_authentication is not None:
        out["enable_iam_database_authentication"] = (
            child_enable_iam_database_authentication.text or ""
        ).lower() == "true"
    child_engine_version = el.find("EngineVersion")
    if child_engine_version is not None:
        out["engine_version"] = str(child_engine_version.text or "")
    child_membership_interval = el.find("MembershipInterval")
    if child_membership_interval is not None:
        import capo_rds.types.membership_interval

        out["membership_interval"] = (
            capo_rds.types.membership_interval._deserialize_query(
                child_membership_interval
            )
        )
    return out
