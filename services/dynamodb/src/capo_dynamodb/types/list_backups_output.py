"""Generated from Smithy shape ``com.amazonaws.dynamodb#ListBackupsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dynamodb.types.backup_arn
    import capo_dynamodb.types.backup_summaries


class ListBackupsOutput(TypedDict, closed=True):
    backup_summaries: NotRequired[
        "capo_dynamodb.types.backup_summaries.BackupSummaries"
    ]
    """<p>List of <code>BackupSummary</code> objects.</p>"""
    last_evaluated_backup_arn: NotRequired["capo_dynamodb.types.backup_arn.BackupArn"]
    """<p> The ARN of the backup last evaluated when the current page of results was returned, inclusive of the current page of results. This value may be specified as the <code>ExclusiveStartBackupArn</code> of a new <code>ListBackups</code> operation in order to fetch the next page of results. </p> <p> If <code>LastEvaluatedBackupArn</code> is empty, then the last page of results has been processed and there are no more results to be retrieved. </p> <p> If <code>LastEvaluatedBackupArn</code> is not empty, this may or may not indicate that there is more data to be returned. All results are guaranteed to have been returned if and only if no value for <code>LastEvaluatedBackupArn</code> is returned. </p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ListBackupsOutput:
    out: ListBackupsOutput = {}  # type: ignore[typeddict-item]
    if data.get("BackupSummaries") is not None:
        import capo_dynamodb.types.backup_summaries

        out["backup_summaries"] = (
            capo_dynamodb.types.backup_summaries._deserialize_aws_json_1_0(
                data["BackupSummaries"]
            )
        )
    if data.get("LastEvaluatedBackupArn") is not None:
        out["last_evaluated_backup_arn"] = data["LastEvaluatedBackupArn"]
    return out
