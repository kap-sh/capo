"""Generated from Smithy shape ``com.amazonaws.appsync#ListSourceApiAssociationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appsync.types.pagination_token
    import capo_appsync.types.source_api_association_summary_list


class ListSourceApiAssociationsResponse(TypedDict, closed=True):
    source_api_association_summaries: NotRequired[
        "capo_appsync.types.source_api_association_summary_list.SourceApiAssociationSummaryList"
    ]
    """<p>The <code>SourceApiAssociationSummary</code> object data.</p>"""
    next_token: NotRequired["capo_appsync.types.pagination_token.PaginationToken"]
    """<p>An identifier that was returned from the previous call to this operation, which you can use to return the next set of items in the list.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListSourceApiAssociationsResponse:
    out: ListSourceApiAssociationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("sourceApiAssociationSummaries") is not None:
        import capo_appsync.types.source_api_association_summary_list

        out["source_api_association_summaries"] = (
            capo_appsync.types.source_api_association_summary_list._deserialize_json(
                data["sourceApiAssociationSummaries"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
