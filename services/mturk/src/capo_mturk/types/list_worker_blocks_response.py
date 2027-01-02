"""Generated from Smithy shape ``com.amazonaws.mturk#ListWorkerBlocksResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mturk.types.integer
    import capo_mturk.types.pagination_token
    import capo_mturk.types.worker_block_list


class ListWorkerBlocksResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_mturk.types.pagination_token.PaginationToken"]
    num_results: NotRequired["capo_mturk.types.integer.Integer"]
    """<p> The number of assignments on the page in the filtered results list, equivalent to the number of assignments returned by this call.</p>"""
    worker_blocks: NotRequired["capo_mturk.types.worker_block_list.WorkerBlockList"]
    """<p> The list of WorkerBlocks, containing the collection of Worker IDs and reasons for blocking.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListWorkerBlocksResponse:
    out: ListWorkerBlocksResponse = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("NumResults") is not None:
        out["num_results"] = data["NumResults"]
    if data.get("WorkerBlocks") is not None:
        import capo_mturk.types.worker_block_list

        out["worker_blocks"] = (
            capo_mturk.types.worker_block_list._deserialize_aws_json_1_1(
                data["WorkerBlocks"]
            )
        )
    return out
