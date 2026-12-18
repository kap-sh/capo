"""Generated from Smithy shape ``com.amazonaws.ebs#ListSnapshotBlocksRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ebs.types.block_index
    import capo_ebs.types.max_results
    import capo_ebs.types.page_token
    import capo_ebs.types.snapshot_id


class ListSnapshotBlocksRequest(TypedDict, closed=True):
    snapshot_id: "capo_ebs.types.snapshot_id.SnapshotId"
    """<p>The ID of the snapshot from which to get block indexes and block tokens.</p>"""
    next_token: NotRequired["capo_ebs.types.page_token.PageToken"]
    """<p>The token to request the next page of results.</p> <p>If you specify <b>NextToken</b>, then <b>StartingBlockIndex</b> is ignored.</p>"""
    max_results: NotRequired["capo_ebs.types.max_results.MaxResults"]
    """<p>The maximum number of blocks to be returned by the request.</p> <p>Even if additional blocks can be retrieved from the snapshot, the request can return less blocks than <b>MaxResults</b> or an empty array of blocks.</p> <p>To retrieve the next set of blocks from the snapshot, make another request with the returned <b>NextToken</b> value. The value of <b>NextToken</b> is <code>null</code> when there are no more blocks to return.</p>"""
    starting_block_index: NotRequired["capo_ebs.types.block_index.BlockIndex"]
    """<p>The block index from which the list should start. The list in the response will start from this block index or the next valid block index in the snapshot.</p> <p>If you specify <b>NextToken</b>, then <b>StartingBlockIndex</b> is ignored.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListSnapshotBlocksRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListSnapshotBlocksRequest:
    out: ListSnapshotBlocksRequest = {}  # type: ignore[typeddict-item]
    if data.get("SnapshotId") is not None:
        out["snapshot_id"] = data["SnapshotId"]
    else:
        out["snapshot_id"] = ""
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    if data.get("StartingBlockIndex") is not None:
        out["starting_block_index"] = data["StartingBlockIndex"]
    return out
