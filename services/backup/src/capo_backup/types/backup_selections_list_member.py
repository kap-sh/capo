"""Generated from Smithy shape ``com.amazonaws.backup#BackupSelectionsListMember``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_backup.types.backup_selection_name
    import capo_backup.types.iam_role_arn
    import capo_backup.types.string
    import capo_backup.types.timestamp


class BackupSelectionsListMember(TypedDict, closed=True):
    selection_id: NotRequired["capo_backup.types.string.string"]
    """<p>Uniquely identifies a request to assign a set of resources to a backup plan.</p>"""
    selection_name: NotRequired[
        "capo_backup.types.backup_selection_name.BackupSelectionName"
    ]
    """<p>The display name of a resource selection document.</p>"""
    backup_plan_id: NotRequired["capo_backup.types.string.string"]
    """<p>Uniquely identifies a backup plan.</p>"""
    creation_date: NotRequired["capo_backup.types.timestamp.timestamp"]
    """<p>The date and time a backup plan is created, in Unix format and Coordinated Universal Time (UTC). The value of <code>CreationDate</code> is accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087 AM.</p>"""
    creator_request_id: NotRequired["capo_backup.types.string.string"]
    """<p>A unique string that identifies the request and allows failed requests to be retried without the risk of running the operation twice. This parameter is optional.</p> <p>If used, this parameter must contain 1 to 50 alphanumeric or '-_.' characters.</p>"""
    iam_role_arn: NotRequired["capo_backup.types.iam_role_arn.IAMRoleArn"]
    """<p>Specifies the IAM role Amazon Resource Name (ARN) to create the target recovery point; for example, <code>arn:aws:iam::123456789012:role/S3Access</code>.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BackupSelectionsListMember:
    out: BackupSelectionsListMember = {}  # type: ignore[typeddict-item]
    if data.get("SelectionId") is not None:
        out["selection_id"] = data["SelectionId"]
    if data.get("SelectionName") is not None:
        out["selection_name"] = data["SelectionName"]
    if data.get("BackupPlanId") is not None:
        out["backup_plan_id"] = data["BackupPlanId"]
    if data.get("CreationDate") is not None:
        import capo_backup.types.timestamp

        out["creation_date"] = capo_backup.types.timestamp._deserialize_json(
            data["CreationDate"]
        )
    if data.get("CreatorRequestId") is not None:
        out["creator_request_id"] = data["CreatorRequestId"]
    if data.get("IamRoleArn") is not None:
        out["iam_role_arn"] = data["IamRoleArn"]
    return out
