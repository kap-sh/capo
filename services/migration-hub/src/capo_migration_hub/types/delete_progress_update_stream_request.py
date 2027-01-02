"""Generated from Smithy shape ``com.amazonaws.migrationhub#DeleteProgressUpdateStreamRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_migration_hub.types.dry_run
    import capo_migration_hub.types.progress_update_stream


class DeleteProgressUpdateStreamRequest(TypedDict, closed=True):
    progress_update_stream_name: (
        "capo_migration_hub.types.progress_update_stream.ProgressUpdateStream"
    )
    """<p>The name of the ProgressUpdateStream. <i>Do not store personal data in this field.</i> </p>"""
    dry_run: NotRequired["capo_migration_hub.types.dry_run.DryRun"]
    """<p>Optional boolean flag to indicate whether any effect should take place. Used to test if the caller has permission to make the call.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeleteProgressUpdateStreamRequest) -> dict:
    out: dict = {}
    out["ProgressUpdateStreamName"] = value["progress_update_stream_name"]
    if "dry_run" in value:
        out["DryRun"] = value["dry_run"]
    return out
