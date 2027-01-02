"""Generated from Smithy shape ``com.amazonaws.lightsail#GetInstanceSnapshotsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.instance_snapshot_list
    import capo_lightsail.types.string


class GetInstanceSnapshotsResult(TypedDict, closed=True):
    instance_snapshots: NotRequired[
        "capo_lightsail.types.instance_snapshot_list.InstanceSnapshotList"
    ]
    """<p>An array of key-value pairs containing information about the results of your get instance snapshots request.</p>"""
    next_page_token: NotRequired["capo_lightsail.types.string.string"]
    """<p>The token to advance to the next page of results from your request.</p> <p>A next page token is not returned if there are no more results to display.</p> <p>To get the next page of results, perform another <code>GetInstanceSnapshots</code> request and specify the next page token using the <code>pageToken</code> parameter.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetInstanceSnapshotsResult:
    out: GetInstanceSnapshotsResult = {}  # type: ignore[typeddict-item]
    if data.get("instanceSnapshots") is not None:
        import capo_lightsail.types.instance_snapshot_list

        out["instance_snapshots"] = (
            capo_lightsail.types.instance_snapshot_list._deserialize_aws_json_1_1(
                data["instanceSnapshots"]
            )
        )
    if data.get("nextPageToken") is not None:
        out["next_page_token"] = data["nextPageToken"]
    return out
