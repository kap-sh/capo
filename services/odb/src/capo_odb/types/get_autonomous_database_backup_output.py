"""Generated from Smithy shape ``com.amazonaws.odb#GetAutonomousDatabaseBackupOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_odb.types.autonomous_database_backup


class GetAutonomousDatabaseBackupOutput(TypedDict, closed=True):
    autonomous_database_backup: NotRequired[
        "capo_odb.types.autonomous_database_backup.AutonomousDatabaseBackup"
    ]
    """<p>The details of the requested Autonomous Database backup.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> GetAutonomousDatabaseBackupOutput:
    out: GetAutonomousDatabaseBackupOutput = {}  # type: ignore[typeddict-item]
    if data.get("autonomousDatabaseBackup") is not None:
        import capo_odb.types.autonomous_database_backup

        out["autonomous_database_backup"] = (
            capo_odb.types.autonomous_database_backup._deserialize_aws_json_1_0(
                data["autonomousDatabaseBackup"]
            )
        )
    return out
