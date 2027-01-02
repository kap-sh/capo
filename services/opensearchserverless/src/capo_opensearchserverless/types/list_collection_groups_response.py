"""Generated from Smithy shape ``com.amazonaws.opensearchserverless#ListCollectionGroupsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearchserverless.types.collection_group_summaries


class ListCollectionGroupsResponse(TypedDict, closed=True):
    collection_group_summaries: NotRequired[
        "capo_opensearchserverless.types.collection_group_summaries.CollectionGroupSummaries"
    ]
    """<p>Details about each collection group.</p>"""
    next_token: NotRequired["str"]
    """<p>When <code>nextToken</code> is returned, there are more results available. The value of <code>nextToken</code> is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ListCollectionGroupsResponse:
    out: ListCollectionGroupsResponse = {}  # type: ignore[typeddict-item]
    if data.get("collectionGroupSummaries") is not None:
        import capo_opensearchserverless.types.collection_group_summaries

        out["collection_group_summaries"] = (
            capo_opensearchserverless.types.collection_group_summaries._deserialize_aws_json_1_0(
                data["collectionGroupSummaries"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
