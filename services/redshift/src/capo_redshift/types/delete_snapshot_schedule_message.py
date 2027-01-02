"""Generated from Smithy shape ``com.amazonaws.redshift#DeleteSnapshotScheduleMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_redshift.types.string


class DeleteSnapshotScheduleMessage(TypedDict, closed=True):
    schedule_identifier: NotRequired["capo_redshift.types.string.String"]
    """<p>A unique identifier of the snapshot schedule to delete.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: DeleteSnapshotScheduleMessage, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "schedule_identifier" in value:
        pairs.append(
            (f"{key_prefix}ScheduleIdentifier", str(value["schedule_identifier"]))
        )
