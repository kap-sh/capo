"""Generated from Smithy shape ``com.amazonaws.backup#CreateLocalBackupVaultInput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_backup.types.arn
    import capo_backup.types.backup_vault_name
    import capo_backup.types.string
    import capo_backup.types.tags


class CreateLocalBackupVaultInput(TypedDict, closed=True):
    appliance_arn: "capo_backup.types.string.string"
    """<p>The Amazon Resource Name (ARN) of the backup appliance to associate with the local backup vault. The appliance must be activated and exist in the same account and Region. You cannot create a local backup vault for an appliance that is pending activation or being deleted.</p>"""
    backup_vault_name: "capo_backup.types.backup_vault_name.BackupVaultName"
    """<p>The name of the local backup vault. The local backup vault represents, in the Amazon Web Services Cloud, the backup storage on the backup appliance. Recovery points in a local backup vault are stored on the appliance, not in the Amazon Web Services Cloud. Backup vault names are unique to the account used to create them and the Amazon Web Services Region where they are created. They consist of letters, numbers, and hyphens.</p>"""
    backup_vault_tags: NotRequired["capo_backup.types.tags.Tags"]
    """<p>The tags to assign to the local backup vault.</p>"""
    encryption_key_arn: "capo_backup.types.arn.ARN"
    """<p>The ARN of the customer managed KMS key that is used to encrypt backups in the local backup vault; for example, <code>arn:aws:kms:us-west-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab</code>.</p> <p>A local backup vault can't use an Amazon Web Services owned key. You can't change the key after the vault is created.</p>"""
    creator_request_id: NotRequired["capo_backup.types.string.string"]
    """<p>A unique string that identifies the request and allows failed requests to be retried without the risk of running the operation twice. This parameter is optional.</p> <p>If used, this parameter must contain 1 to 50 alphanumeric or '-_.' characters.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: CreateLocalBackupVaultInput) -> dict:
    out: dict = {}
    out["ApplianceArn"] = value["appliance_arn"]
    if "backup_vault_tags" in value:
        import capo_backup.types.tags

        out["BackupVaultTags"] = capo_backup.types.tags.serialize_json(
            value["backup_vault_tags"]
        )
    out["EncryptionKeyArn"] = value["encryption_key_arn"]
    if "creator_request_id" in value:
        out["CreatorRequestId"] = value["creator_request_id"]
    return out


def deserialize_json(data: dict) -> CreateLocalBackupVaultInput:
    out: CreateLocalBackupVaultInput = {}  # type: ignore[typeddict-item]
    if data.get("ApplianceArn") is not None:
        out["appliance_arn"] = data["ApplianceArn"]
    else:
        out["appliance_arn"] = ""
    if data.get("BackupVaultName") is not None:
        out["backup_vault_name"] = data["BackupVaultName"]
    else:
        out["backup_vault_name"] = ""
    if data.get("BackupVaultTags") is not None:
        import capo_backup.types.tags

        out["backup_vault_tags"] = capo_backup.types.tags.deserialize_json(
            data["BackupVaultTags"]
        )
    if data.get("EncryptionKeyArn") is not None:
        out["encryption_key_arn"] = data["EncryptionKeyArn"]
    else:
        out["encryption_key_arn"] = ""
    if data.get("CreatorRequestId") is not None:
        out["creator_request_id"] = data["CreatorRequestId"]
    return out


def redact_sensitive(value: CreateLocalBackupVaultInput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "backup_vault_tags" in value:
        out["backup_vault_tags"] = "*** Sensitive Data Redacted ***"
    return out
