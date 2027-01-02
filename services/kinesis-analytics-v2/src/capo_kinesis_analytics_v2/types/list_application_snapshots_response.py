"""Generated from Smithy shape ``com.amazonaws.kinesisanalyticsv2#ListApplicationSnapshotsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kinesis_analytics_v2.types.next_token
    import capo_kinesis_analytics_v2.types.snapshot_summaries


class ListApplicationSnapshotsResponse(TypedDict, closed=True):
    snapshot_summaries: NotRequired[
        "capo_kinesis_analytics_v2.types.snapshot_summaries.SnapshotSummaries"
    ]
    """<p>A collection of objects containing information about the application snapshots.</p>"""
    next_token: NotRequired["capo_kinesis_analytics_v2.types.next_token.NextToken"]
    """<p>The token for the next set of results, or <code>null</code> if there are no additional results.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListApplicationSnapshotsResponse:
    out: ListApplicationSnapshotsResponse = {}  # type: ignore[typeddict-item]
    if data.get("SnapshotSummaries") is not None:
        import capo_kinesis_analytics_v2.types.snapshot_summaries

        out["snapshot_summaries"] = (
            capo_kinesis_analytics_v2.types.snapshot_summaries._deserialize_aws_json_1_1(
                data["SnapshotSummaries"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
