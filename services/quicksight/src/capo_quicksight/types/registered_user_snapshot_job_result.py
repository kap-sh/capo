"""Generated from Smithy shape ``com.amazonaws.quicksight#RegisteredUserSnapshotJobResult``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.snapshot_job_result_file_group_list


class RegisteredUserSnapshotJobResult(TypedDict, closed=True):
    file_groups: NotRequired[
        "capo_quicksight.types.snapshot_job_result_file_group_list.SnapshotJobResultFileGroupList"
    ]
    """<p>A list of <code>SnapshotJobResultFileGroup</code> objects that contain information on the files that are requested for registered user during a <code>StartDashboardSnapshotJob</code> API call. If the job succeeds, these objects contain the location where the snapshot artifacts are stored. If the job fails, the objects contain information about the error that caused the job to fail.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RegisteredUserSnapshotJobResult:
    out: RegisteredUserSnapshotJobResult = {}  # type: ignore[typeddict-item]
    if data.get("FileGroups") is not None:
        import capo_quicksight.types.snapshot_job_result_file_group_list

        out["file_groups"] = (
            capo_quicksight.types.snapshot_job_result_file_group_list._deserialize_json(
                data["FileGroups"]
            )
        )
    return out


def _redact_sensitive(value: RegisteredUserSnapshotJobResult) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "file_groups" in value:
        import capo_quicksight.types.snapshot_job_result_file_group_list

        out["file_groups"] = (
            capo_quicksight.types.snapshot_job_result_file_group_list._redact_sensitive(
                value["file_groups"]
            )
        )
    return out
