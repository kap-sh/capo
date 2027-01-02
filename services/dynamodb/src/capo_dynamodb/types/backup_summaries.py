"""Generated from Smithy shape ``com.amazonaws.dynamodb#BackupSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_dynamodb.types.backup_summary

BackupSummaries: TypeAlias = list["capo_dynamodb.types.backup_summary.BackupSummary"]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> BackupSummaries:
    import capo_dynamodb.types.backup_summary

    out: BackupSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_dynamodb.types.backup_summary._deserialize_aws_json_1_0(item))
    return out
