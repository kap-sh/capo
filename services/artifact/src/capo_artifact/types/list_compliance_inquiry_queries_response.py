"""Generated from Smithy shape ``com.amazonaws.artifact#ListComplianceInquiryQueriesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_artifact.types.next_token_attribute
    import capo_artifact.types.queries_list


class ListComplianceInquiryQueriesResponse(TypedDict, closed=True):
    queries: NotRequired["capo_artifact.types.queries_list.QueriesList"]
    """<p>List of compliance query summaries.</p>"""
    next_token: NotRequired[
        "capo_artifact.types.next_token_attribute.NextTokenAttribute"
    ]
    """<p>Pagination token to request the next page of resources.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListComplianceInquiryQueriesResponse:
    out: ListComplianceInquiryQueriesResponse = {}  # type: ignore[typeddict-item]
    if data.get("queries") is not None:
        import capo_artifact.types.queries_list

        out["queries"] = capo_artifact.types.queries_list._deserialize_json(
            data["queries"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
