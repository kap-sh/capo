"""Generated from Smithy shape ``com.amazonaws.odb#AutonomousDatabaseBackupList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_odb.types.autonomous_database_backup_summary

AutonomousDatabaseBackupList: TypeAlias = list[
    "capo_odb.types.autonomous_database_backup_summary.AutonomousDatabaseBackupSummary"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> AutonomousDatabaseBackupList:
    import capo_odb.types.autonomous_database_backup_summary

    out: AutonomousDatabaseBackupList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_odb.types.autonomous_database_backup_summary._deserialize_aws_json_1_0(
                item
            )
        )
    return out
