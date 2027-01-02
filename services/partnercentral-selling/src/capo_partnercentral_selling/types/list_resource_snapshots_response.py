"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#ListResourceSnapshotsResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.resource_snapshot_summary_list


class ListResourceSnapshotsResponse(TypedDict, closed=True):
    resource_snapshot_summaries: "capo_partnercentral_selling.types.resource_snapshot_summary_list.ResourceSnapshotSummaryList"
    """<p> An array of resource snapshot summary objects. </p>"""
    next_token: NotRequired["str"]
    """<p> The token to retrieve the next set of results. If there are no additional results, this value is null. </p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ListResourceSnapshotsResponse:
    out: ListResourceSnapshotsResponse = {}  # type: ignore[typeddict-item]
    if data.get("ResourceSnapshotSummaries") is not None:
        import capo_partnercentral_selling.types.resource_snapshot_summary_list

        out["resource_snapshot_summaries"] = (
            capo_partnercentral_selling.types.resource_snapshot_summary_list._deserialize_aws_json_1_0(
                data["ResourceSnapshotSummaries"]
            )
        )
    else:
        out["resource_snapshot_summaries"] = []
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out


def _redact_sensitive(value: ListResourceSnapshotsResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "resource_snapshot_summaries" in value:
        import capo_partnercentral_selling.types.resource_snapshot_summary_list

        out["resource_snapshot_summaries"] = (
            capo_partnercentral_selling.types.resource_snapshot_summary_list._redact_sensitive(
                value["resource_snapshot_summaries"]
            )
        )
    return out
