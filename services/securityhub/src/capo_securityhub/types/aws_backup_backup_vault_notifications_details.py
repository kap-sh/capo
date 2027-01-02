"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsBackupBackupVaultNotificationsDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string
    import capo_securityhub.types.non_empty_string_list


class AwsBackupBackupVaultNotificationsDetails(TypedDict, closed=True):
    backup_vault_events: NotRequired[
        "capo_securityhub.types.non_empty_string_list.NonEmptyStringList"
    ]
    """<p>An array of events that indicate the status of jobs to back up resources to the backup vault. The following events are supported:</p> <ul> <li> <p> <code>BACKUP_JOB_STARTED | BACKUP_JOB_COMPLETED</code> </p> </li> <li> <p> <code>COPY_JOB_STARTED | COPY_JOB_SUCCESSFUL | COPY_JOB_FAILED</code> </p> </li> <li> <p> <code>RESTORE_JOB_STARTED | RESTORE_JOB_COMPLETED | RECOVERY_POINT_MODIFIED</code> </p> </li> <li> <p> <code>S3_BACKUP_OBJECT_FAILED | S3_RESTORE_OBJECT_FAILED</code> </p> </li> </ul>"""
    sns_topic_arn: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The Amazon Resource Name (ARN) that uniquely identifies the Amazon SNS topic for a backup vault's events. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AwsBackupBackupVaultNotificationsDetails) -> dict:
    out: dict = {}
    if "backup_vault_events" in value:
        import capo_securityhub.types.non_empty_string_list

        out["BackupVaultEvents"] = (
            capo_securityhub.types.non_empty_string_list._serialize_json(
                value["backup_vault_events"]
            )
        )
    if "sns_topic_arn" in value:
        out["SnsTopicArn"] = value["sns_topic_arn"]
    return out


def _deserialize_json(data: dict) -> AwsBackupBackupVaultNotificationsDetails:
    out: AwsBackupBackupVaultNotificationsDetails = {}  # type: ignore[typeddict-item]
    if data.get("BackupVaultEvents") is not None:
        import capo_securityhub.types.non_empty_string_list

        out["backup_vault_events"] = (
            capo_securityhub.types.non_empty_string_list._deserialize_json(
                data["BackupVaultEvents"]
            )
        )
    if data.get("SnsTopicArn") is not None:
        out["sns_topic_arn"] = data["SnsTopicArn"]
    return out
