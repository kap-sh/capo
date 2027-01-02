"""Generated from Smithy shape ``com.amazonaws.context#ListCurationProposalsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_context.types.curation_proposal_summary_list
    import capo_context.types.pagination_token


class ListCurationProposalsResponse(TypedDict, closed=True):
    items: (
        "capo_context.types.curation_proposal_summary_list.CurationProposalSummaryList"
    )
    """<p>The curation proposals, as summaries. Always present, and empty when there are none.</p>"""
    next_token: NotRequired["capo_context.types.pagination_token.PaginationToken"]
    """<p>Pagination cursor for the next page. Absent when no more results exist.</p>"""


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ListCurationProposalsResponse:
    out: ListCurationProposalsResponse = {}  # type: ignore[typeddict-item]
    if data.get("items") is not None:
        import capo_context.types.curation_proposal_summary_list

        out["items"] = (
            capo_context.types.curation_proposal_summary_list._deserialize_cbor(
                data["items"]
            )
        )
    else:
        out["items"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
