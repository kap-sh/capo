"""Generated from Smithy shape ``com.amazonaws.batch#ListQuotaSharesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_batch.types.quota_share_list
    import capo_batch.types.string


class ListQuotaSharesResponse(TypedDict, closed=True):
    quota_shares: NotRequired["capo_batch.types.quota_share_list.QuotaShareList"]
    """<p>A list of quota shares that match the request.</p>"""
    next_token: NotRequired["capo_batch.types.string.String"]
    """<p>The <code>nextToken</code> value to include in a future <code>ListQuotaShares</code> request. When the results of a <code>ListQuotaShares</code> request exceed <code>maxResults</code>, this value can be used to retrieve the next page of results. This value is <code>null</code> when there are no more results to return.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListQuotaSharesResponse:
    out: ListQuotaSharesResponse = {}  # type: ignore[typeddict-item]
    if data.get("quotaShares") is not None:
        import capo_batch.types.quota_share_list

        out["quota_shares"] = capo_batch.types.quota_share_list._deserialize_json(
            data["quotaShares"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
