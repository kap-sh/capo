"""Generated from Smithy shape ``com.amazonaws.drs#DescribeJobLogItemsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_drs.types.job_logs
    import capo_drs.types.pagination_token


class DescribeJobLogItemsResponse(TypedDict, closed=True):
    items: NotRequired["capo_drs.types.job_logs.JobLogs"]
    """<p>An array of Job log items.</p>"""
    next_token: NotRequired["capo_drs.types.pagination_token.PaginationToken"]
    """<p>The token of the next Job log items to retrieve.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeJobLogItemsResponse:
    out: DescribeJobLogItemsResponse = {}  # type: ignore[typeddict-item]
    if data.get("items") is not None:
        import capo_drs.types.job_logs

        out["items"] = capo_drs.types.job_logs._deserialize_json(data["items"])
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
