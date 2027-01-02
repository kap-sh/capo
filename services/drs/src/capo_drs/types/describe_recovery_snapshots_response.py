"""Generated from Smithy shape ``com.amazonaws.drs#DescribeRecoverySnapshotsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_drs.types.pagination_token
    import capo_drs.types.recovery_snapshots_list


class DescribeRecoverySnapshotsResponse(TypedDict, closed=True):
    items: NotRequired["capo_drs.types.recovery_snapshots_list.RecoverySnapshotsList"]
    """<p>An array of Recovery Snapshots.</p>"""
    next_token: NotRequired["capo_drs.types.pagination_token.PaginationToken"]
    """<p>The token of the next Recovery Snapshot to retrieve.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeRecoverySnapshotsResponse:
    out: DescribeRecoverySnapshotsResponse = {}  # type: ignore[typeddict-item]
    if data.get("items") is not None:
        import capo_drs.types.recovery_snapshots_list

        out["items"] = capo_drs.types.recovery_snapshots_list._deserialize_json(
            data["items"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
