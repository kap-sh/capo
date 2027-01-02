"""Generated from Smithy shape ``com.amazonaws.kinesisanalyticsv2#ListSnapshotsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kinesis_analytics_v2.types.next_token
    import capo_kinesis_analytics_v2.types.snapshot_info_list


class ListSnapshotsResponse(TypedDict, closed=True):
    snapshot_info_list: (
        "capo_kinesis_analytics_v2.types.snapshot_info_list.SnapshotInfoList"
    )
    """<p>A list of <code>SnapshotInfo</code> objects.</p>"""
    next_token: NotRequired["capo_kinesis_analytics_v2.types.next_token.NextToken"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListSnapshotsResponse:
    out: ListSnapshotsResponse = {}  # type: ignore[typeddict-item]
    if data.get("SnapshotInfoList") is not None:
        import capo_kinesis_analytics_v2.types.snapshot_info_list

        out["snapshot_info_list"] = (
            capo_kinesis_analytics_v2.types.snapshot_info_list._deserialize_aws_json_1_1(
                data["SnapshotInfoList"]
            )
        )
    else:
        out["snapshot_info_list"] = []
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
