"""Generated from Smithy shape ``com.amazonaws.mturk#ListWorkerBlocksRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mturk.types.pagination_token
    import capo_mturk.types.result_size


class ListWorkerBlocksRequest(TypedDict, closed=True):
    next_token: NotRequired["capo_mturk.types.pagination_token.PaginationToken"]
    """<p>Pagination token</p>"""
    max_results: NotRequired["capo_mturk.types.result_size.ResultSize"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ListWorkerBlocksRequest) -> dict:
    out: dict = {}
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    return out
