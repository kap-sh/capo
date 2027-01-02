"""Generated from Smithy shape ``com.amazonaws.backupsearch#SearchJobBackupsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_backupsearch.types.resource_type
    import capo_backupsearch.types.search_job_state


class SearchJobBackupsResult(TypedDict, closed=True):
    status: NotRequired["capo_backupsearch.types.search_job_state.SearchJobState"]
    """<p>This is the status of the search job backup result.</p>"""
    status_message: NotRequired["str"]
    """<p>This is the status message included with the results.</p>"""
    resource_type: NotRequired["capo_backupsearch.types.resource_type.ResourceType"]
    """<p>This is the resource type of the search.</p>"""
    backup_resource_arn: NotRequired["str"]
    """<p>The Amazon Resource Name (ARN) that uniquely identifies the backup resources.</p>"""
    source_resource_arn: NotRequired["str"]
    """<p>The Amazon Resource Name (ARN) that uniquely identifies the source resources.</p>"""
    index_creation_time: NotRequired["datetime.datetime"]
    """<p>This is the creation time of the backup index.</p>"""
    backup_creation_time: NotRequired["datetime.datetime"]
    """<p>This is the creation time of the backup (recovery point).</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SearchJobBackupsResult:
    out: SearchJobBackupsResult = {}  # type: ignore[typeddict-item]
    if data.get("Status") is not None:
        import capo_backupsearch.types.search_job_state

        out["status"] = capo_backupsearch.types.search_job_state._deserialize_json(
            data["Status"]
        )
    if data.get("StatusMessage") is not None:
        out["status_message"] = data["StatusMessage"]
    if data.get("ResourceType") is not None:
        import capo_backupsearch.types.resource_type

        out["resource_type"] = capo_backupsearch.types.resource_type._deserialize_json(
            data["ResourceType"]
        )
    if data.get("BackupResourceArn") is not None:
        out["backup_resource_arn"] = data["BackupResourceArn"]
    if data.get("SourceResourceArn") is not None:
        out["source_resource_arn"] = data["SourceResourceArn"]
    if data.get("IndexCreationTime") is not None:
        import capo_backupsearch.types._prelude.timestamp

        out["index_creation_time"] = (
            capo_backupsearch.types._prelude.timestamp._deserialize_json(
                data["IndexCreationTime"]
            )
        )
    if data.get("BackupCreationTime") is not None:
        import capo_backupsearch.types._prelude.timestamp

        out["backup_creation_time"] = (
            capo_backupsearch.types._prelude.timestamp._deserialize_json(
                data["BackupCreationTime"]
            )
        )
    return out
