"""Generated from Smithy shape ``com.amazonaws.rds#CancelExportTaskMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rds.types.string


class CancelExportTaskMessage(TypedDict, closed=True):
    export_task_identifier: NotRequired["capo_rds.types.string.String"]
    """<p>The identifier of the snapshot or cluster export task to cancel.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: CancelExportTaskMessage, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "export_task_identifier" in value:
        pairs.append(
            (f"{key_prefix}ExportTaskIdentifier", str(value["export_task_identifier"]))
        )
