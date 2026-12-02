"""Generated from Smithy shape ``com.amazonaws.backup#GetBackupVaultNotificationsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_backup.types.arn
    import capo_backup.types.backup_vault_events
    import capo_backup.types.backup_vault_name
    import capo_backup.types.reports_in_s3_configuration


class GetBackupVaultNotificationsOutput(TypedDict, closed=True):
    backup_vault_name: NotRequired[
        "capo_backup.types.backup_vault_name.BackupVaultName"
    ]
    """<p>The name of a logical container where backups are stored. Backup vaults are identified by names that are unique to the account used to create them and the Region where they are created.</p>"""
    backup_vault_arn: NotRequired["capo_backup.types.arn.ARN"]
    """<p>An Amazon Resource Name (ARN) that uniquely identifies a backup vault; for example, <code>arn:aws:backup:us-east-1:123456789012:backup-vault:aBackupVault</code>.</p>"""
    sns_topic_arn: NotRequired["capo_backup.types.arn.ARN"]
    """<p>An ARN that uniquely identifies an Amazon Simple Notification Service (Amazon SNS) topic; for example, <code>arn:aws:sns:us-west-2:111122223333:MyTopic</code>.</p>"""
    backup_vault_events: NotRequired[
        "capo_backup.types.backup_vault_events.BackupVaultEvents"
    ]
    """<p>An array of events that indicate the status of jobs to back up resources to the backup vault.</p>"""
    reports_in_s3: NotRequired[
        "capo_backup.types.reports_in_s3_configuration.ReportsInS3Configuration"
    ]
    """<p>The configuration that Backup uses to deliver file-level error reports for jobs in this local backup vault to an Amazon S3 bucket. This value is returned only for local backup vaults that have reports configured.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetBackupVaultNotificationsOutput) -> dict:
    out: dict = {}
    if "backup_vault_name" in value:
        out["BackupVaultName"] = value["backup_vault_name"]
    if "backup_vault_arn" in value:
        out["BackupVaultArn"] = value["backup_vault_arn"]
    if "sns_topic_arn" in value:
        out["SNSTopicArn"] = value["sns_topic_arn"]
    if "backup_vault_events" in value:
        import capo_backup.types.backup_vault_events

        out["BackupVaultEvents"] = capo_backup.types.backup_vault_events.serialize_json(
            value["backup_vault_events"]
        )
    if "reports_in_s3" in value:
        import capo_backup.types.reports_in_s3_configuration

        out["ReportsInS3"] = (
            capo_backup.types.reports_in_s3_configuration.serialize_json(
                value["reports_in_s3"]
            )
        )
    return out


def deserialize_json(data: dict) -> GetBackupVaultNotificationsOutput:
    out: GetBackupVaultNotificationsOutput = {}  # type: ignore[typeddict-item]
    if data.get("BackupVaultName") is not None:
        out["backup_vault_name"] = data["BackupVaultName"]
    if data.get("BackupVaultArn") is not None:
        out["backup_vault_arn"] = data["BackupVaultArn"]
    if data.get("SNSTopicArn") is not None:
        out["sns_topic_arn"] = data["SNSTopicArn"]
    if data.get("BackupVaultEvents") is not None:
        import capo_backup.types.backup_vault_events

        out["backup_vault_events"] = (
            capo_backup.types.backup_vault_events.deserialize_json(
                data["BackupVaultEvents"]
            )
        )
    if data.get("ReportsInS3") is not None:
        import capo_backup.types.reports_in_s3_configuration

        out["reports_in_s3"] = (
            capo_backup.types.reports_in_s3_configuration.deserialize_json(
                data["ReportsInS3"]
            )
        )
    return out
