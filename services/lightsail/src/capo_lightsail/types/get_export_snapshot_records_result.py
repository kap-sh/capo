"""Generated from Smithy shape ``com.amazonaws.lightsail#GetExportSnapshotRecordsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.export_snapshot_record_list
    import capo_lightsail.types.string


class GetExportSnapshotRecordsResult(TypedDict, closed=True):
    export_snapshot_records: NotRequired[
        "capo_lightsail.types.export_snapshot_record_list.ExportSnapshotRecordList"
    ]
    """<p>A list of objects describing the export snapshot records.</p>"""
    next_page_token: NotRequired["capo_lightsail.types.string.string"]
    """<p>The token to advance to the next page of results from your request.</p> <p>A next page token is not returned if there are no more results to display.</p> <p>To get the next page of results, perform another <code>GetExportSnapshotRecords</code> request and specify the next page token using the <code>pageToken</code> parameter.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetExportSnapshotRecordsResult:
    out: GetExportSnapshotRecordsResult = {}  # type: ignore[typeddict-item]
    if data.get("exportSnapshotRecords") is not None:
        import capo_lightsail.types.export_snapshot_record_list

        out["export_snapshot_records"] = (
            capo_lightsail.types.export_snapshot_record_list._deserialize_aws_json_1_1(
                data["exportSnapshotRecords"]
            )
        )
    if data.get("nextPageToken") is not None:
        out["next_page_token"] = data["nextPageToken"]
    return out
