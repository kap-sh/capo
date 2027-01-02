"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsBackupBackupPlanDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.aws_backup_backup_plan_backup_plan_details
    import capo_securityhub.types.non_empty_string


class AwsBackupBackupPlanDetails(TypedDict, closed=True):
    backup_plan: NotRequired[
        "capo_securityhub.types.aws_backup_backup_plan_backup_plan_details.AwsBackupBackupPlanBackupPlanDetails"
    ]
    """<p>Uniquely identifies the backup plan to be associated with the selection of resources. </p>"""
    backup_plan_arn: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p>An Amazon Resource Name (ARN) that uniquely identifies the backup plan. </p>"""
    backup_plan_id: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p>A unique ID for the backup plan. </p>"""
    version_id: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>Unique, randomly generated, Unicode, UTF-8 encoded strings. Version IDs cannot be edited. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AwsBackupBackupPlanDetails) -> dict:
    out: dict = {}
    if "backup_plan" in value:
        import capo_securityhub.types.aws_backup_backup_plan_backup_plan_details

        out["BackupPlan"] = (
            capo_securityhub.types.aws_backup_backup_plan_backup_plan_details._serialize_json(
                value["backup_plan"]
            )
        )
    if "backup_plan_arn" in value:
        out["BackupPlanArn"] = value["backup_plan_arn"]
    if "backup_plan_id" in value:
        out["BackupPlanId"] = value["backup_plan_id"]
    if "version_id" in value:
        out["VersionId"] = value["version_id"]
    return out


def _deserialize_json(data: dict) -> AwsBackupBackupPlanDetails:
    out: AwsBackupBackupPlanDetails = {}  # type: ignore[typeddict-item]
    if data.get("BackupPlan") is not None:
        import capo_securityhub.types.aws_backup_backup_plan_backup_plan_details

        out["backup_plan"] = (
            capo_securityhub.types.aws_backup_backup_plan_backup_plan_details._deserialize_json(
                data["BackupPlan"]
            )
        )
    if data.get("BackupPlanArn") is not None:
        out["backup_plan_arn"] = data["BackupPlanArn"]
    if data.get("BackupPlanId") is not None:
        out["backup_plan_id"] = data["BackupPlanId"]
    if data.get("VersionId") is not None:
        out["version_id"] = data["VersionId"]
    return out
