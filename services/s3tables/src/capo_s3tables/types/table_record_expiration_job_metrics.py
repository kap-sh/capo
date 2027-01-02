"""Generated from Smithy shape ``com.amazonaws.s3tables#TableRecordExpirationJobMetrics``."""

from typing_extensions import NotRequired, TypedDict


class TableRecordExpirationJobMetrics(TypedDict, closed=True):
    deleted_data_files: NotRequired["int"]
    """<p>The total number of data files that were removed when the job ran.</p>"""
    deleted_records: NotRequired["int"]
    """<p>The total number of records that were removed when the job ran.</p>"""
    removed_files_size: NotRequired["int"]
    """<p>The total size (in bytes) of the data files that were removed when the job ran.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> TableRecordExpirationJobMetrics:
    out: TableRecordExpirationJobMetrics = {}  # type: ignore[typeddict-item]
    if data.get("deletedDataFiles") is not None:
        out["deleted_data_files"] = data["deletedDataFiles"]
    if data.get("deletedRecords") is not None:
        out["deleted_records"] = data["deletedRecords"]
    if data.get("removedFilesSize") is not None:
        out["removed_files_size"] = data["removedFilesSize"]
    return out
