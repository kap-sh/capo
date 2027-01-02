"""Generated from Smithy shape ``com.amazonaws.dynamodb#DeleteBackupOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dynamodb.types.backup_description


class DeleteBackupOutput(TypedDict, closed=True):
    backup_description: NotRequired[
        "capo_dynamodb.types.backup_description.BackupDescription"
    ]
    """<p>Contains the description of the backup created for the table.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> DeleteBackupOutput:
    out: DeleteBackupOutput = {}  # type: ignore[typeddict-item]
    if data.get("BackupDescription") is not None:
        import capo_dynamodb.types.backup_description

        out["backup_description"] = (
            capo_dynamodb.types.backup_description._deserialize_aws_json_1_0(
                data["BackupDescription"]
            )
        )
    return out
