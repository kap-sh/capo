"""Generated from Smithy shape ``com.amazonaws.opensearchserverless#ListCollectionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearchserverless.types.collection_summaries


class ListCollectionsResponse(TypedDict, closed=True):
    collection_summaries: NotRequired[
        "capo_opensearchserverless.types.collection_summaries.CollectionSummaries"
    ]
    """<p>Details about each collection.</p>"""
    next_token: NotRequired["str"]
    """<p>When <code>nextToken</code> is returned, there are more results available. The value of <code>nextToken</code> is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ListCollectionsResponse:
    out: ListCollectionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("collectionSummaries") is not None:
        import capo_opensearchserverless.types.collection_summaries

        out["collection_summaries"] = (
            capo_opensearchserverless.types.collection_summaries._deserialize_aws_json_1_0(
                data["collectionSummaries"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
