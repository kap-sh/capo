"""Generated from Smithy shape ``com.amazonaws.ec2#ListSnapshotsInRecycleBinResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.snapshot_recycle_bin_info_list
    import capo_ec2.types.string


class ListSnapshotsInRecycleBinResult(TypedDict, closed=True):
    snapshots: NotRequired[
        "capo_ec2.types.snapshot_recycle_bin_info_list.SnapshotRecycleBinInfoList"
    ]
    """<p>Information about the snapshots.</p>"""
    next_token: NotRequired["capo_ec2.types.string.String"]
    """<p>The token to include in another request to get the next page of items. This value is <code>null</code> when there are no more items to return.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> ListSnapshotsInRecycleBinResult:
    out: ListSnapshotsInRecycleBinResult = {}  # type: ignore[typeddict-item]
    child_snapshots = el.find("snapshotSet")
    if child_snapshots is not None:
        import capo_ec2.types.snapshot_recycle_bin_info_list

        out["snapshots"] = (
            capo_ec2.types.snapshot_recycle_bin_info_list._deserialize_ec2_query(
                child_snapshots
            )
        )
    child_next_token = el.find("nextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    return out
