"""Generated from Smithy shape ``com.amazonaws.cloudtrail#ImportStatistics``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudtrail.types.long


class ImportStatistics(TypedDict, closed=True):
    prefixes_found: NotRequired["capo_cloudtrail.types.long.Long"]
    """<p> The number of S3 prefixes found for the import. </p>"""
    prefixes_completed: NotRequired["capo_cloudtrail.types.long.Long"]
    """<p> The number of S3 prefixes that completed import. </p>"""
    files_completed: NotRequired["capo_cloudtrail.types.long.Long"]
    """<p>The number of log files that completed import.</p>"""
    events_completed: NotRequired["capo_cloudtrail.types.long.Long"]
    """<p> The number of trail events imported into the event data store. </p>"""
    failed_entries: NotRequired["capo_cloudtrail.types.long.Long"]
    """<p> The number of failed entries. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ImportStatistics:
    out: ImportStatistics = {}  # type: ignore[typeddict-item]
    if data.get("PrefixesFound") is not None:
        out["prefixes_found"] = data["PrefixesFound"]
    if data.get("PrefixesCompleted") is not None:
        out["prefixes_completed"] = data["PrefixesCompleted"]
    if data.get("FilesCompleted") is not None:
        out["files_completed"] = data["FilesCompleted"]
    if data.get("EventsCompleted") is not None:
        out["events_completed"] = data["EventsCompleted"]
    if data.get("FailedEntries") is not None:
        out["failed_entries"] = data["FailedEntries"]
    return out
