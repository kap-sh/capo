"""Generated from Smithy shape ``com.amazonaws.codegurureviewer#ListRepositoryAssociationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codeguru_reviewer.types.next_token
    import capo_codeguru_reviewer.types.repository_association_summaries


class ListRepositoryAssociationsResponse(TypedDict, closed=True):
    repository_association_summaries: NotRequired[
        "capo_codeguru_reviewer.types.repository_association_summaries.RepositoryAssociationSummaries"
    ]
    """<p>A list of repository associations that meet the criteria of the request.</p>"""
    next_token: NotRequired["capo_codeguru_reviewer.types.next_token.NextToken"]
    """<p>The <code>nextToken</code> value to include in a future <code>ListRecommendations</code> request. When the results of a <code>ListRecommendations</code> request exceed <code>maxResults</code>, this value can be used to retrieve the next page of results. This value is <code>null</code> when there are no more results to return. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListRepositoryAssociationsResponse:
    out: ListRepositoryAssociationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("RepositoryAssociationSummaries") is not None:
        import capo_codeguru_reviewer.types.repository_association_summaries

        out["repository_association_summaries"] = (
            capo_codeguru_reviewer.types.repository_association_summaries._deserialize_json(
                data["RepositoryAssociationSummaries"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
