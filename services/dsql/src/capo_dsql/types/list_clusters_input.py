"""Generated from Smithy shape ``com.amazonaws.dsql#ListClustersInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dsql.types.include_deleted
    import capo_dsql.types.max_results
    import capo_dsql.types.next_token


class ListClustersInput(TypedDict, closed=True):
    max_results: NotRequired["capo_dsql.types.max_results.MaxResults"]
    """<p>An optional parameter that specifies the maximum number of results to return. You can use nextToken to display the next page of results.</p>"""
    next_token: NotRequired["capo_dsql.types.next_token.NextToken"]
    """<p>If your initial ListClusters operation returns a nextToken, you can include the returned nextToken in following ListClusters operations, which returns results in the next page.</p>"""
    include_deleted: NotRequired["capo_dsql.types.include_deleted.IncludeDeleted"]
    """<p>Specifies whether to include deleted clusters that you can still recover. If <code>true</code>, the list includes deleted clusters whose <code>recoverableUntil</code> time hasn't passed. If you omit this parameter or specify <code>false</code>, deleted clusters aren't listed.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListClustersInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListClustersInput:
    out: ListClustersInput = {}  # type: ignore[typeddict-item]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("includeDeleted") is not None:
        out["include_deleted"] = data["includeDeleted"]
    return out
