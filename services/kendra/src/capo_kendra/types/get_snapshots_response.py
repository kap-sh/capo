"""Generated from Smithy shape ``com.amazonaws.kendra#GetSnapshotsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kendra.types.next_token
    import capo_kendra.types.snapshots_data_header_fields
    import capo_kendra.types.snapshots_data_records
    import capo_kendra.types.time_range


class GetSnapshotsResponse(TypedDict, closed=True):
    snap_shot_time_filter: NotRequired["capo_kendra.types.time_range.TimeRange"]
    """<p>The Unix timestamp for the beginning and end of the time window for the search metrics data.</p>"""
    snapshots_data_header: NotRequired[
        "capo_kendra.types.snapshots_data_header_fields.SnapshotsDataHeaderFields"
    ]
    """<p>The column headers for the search metrics data.</p>"""
    snapshots_data: NotRequired[
        "capo_kendra.types.snapshots_data_records.SnapshotsDataRecords"
    ]
    """<p>The search metrics data. The data returned depends on the metric type you requested.</p>"""
    next_token: NotRequired["capo_kendra.types.next_token.NextToken"]
    """<p>If the response is truncated, Amazon Kendra returns this token, which you can use in a later request to retrieve the next set of search metrics data.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetSnapshotsResponse:
    out: GetSnapshotsResponse = {}  # type: ignore[typeddict-item]
    if data.get("SnapShotTimeFilter") is not None:
        import capo_kendra.types.time_range

        out["snap_shot_time_filter"] = (
            capo_kendra.types.time_range._deserialize_aws_json_1_1(
                data["SnapShotTimeFilter"]
            )
        )
    if data.get("SnapshotsDataHeader") is not None:
        import capo_kendra.types.snapshots_data_header_fields

        out["snapshots_data_header"] = (
            capo_kendra.types.snapshots_data_header_fields._deserialize_aws_json_1_1(
                data["SnapshotsDataHeader"]
            )
        )
    if data.get("SnapshotsData") is not None:
        import capo_kendra.types.snapshots_data_records

        out["snapshots_data"] = (
            capo_kendra.types.snapshots_data_records._deserialize_aws_json_1_1(
                data["SnapshotsData"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
