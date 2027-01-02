"""Generated from Smithy shape ``com.amazonaws.managedblockchain#ListInvitationsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_managedblockchain.types.pagination_token
    import capo_managedblockchain.types.proposal_list_max_results


class ListInvitationsInput(TypedDict, closed=True):
    max_results: NotRequired[
        "capo_managedblockchain.types.proposal_list_max_results.ProposalListMaxResults"
    ]
    """<p>The maximum number of invitations to return.</p>"""
    next_token: NotRequired[
        "capo_managedblockchain.types.pagination_token.PaginationToken"
    ]
    """<p>The pagination token that indicates the next set of results to retrieve.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListInvitationsInput) -> dict:
    out: dict = {}
    return out
