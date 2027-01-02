"""Generated from Smithy shape ``com.amazonaws.managedblockchain#ListProposalVotesOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_managedblockchain.types.pagination_token
    import capo_managedblockchain.types.proposal_vote_list


class ListProposalVotesOutput(TypedDict, closed=True):
    proposal_votes: NotRequired[
        "capo_managedblockchain.types.proposal_vote_list.ProposalVoteList"
    ]
    """<p> The list of votes. </p>"""
    next_token: NotRequired[
        "capo_managedblockchain.types.pagination_token.PaginationToken"
    ]
    """<p> The pagination token that indicates the next set of results to retrieve. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListProposalVotesOutput:
    out: ListProposalVotesOutput = {}  # type: ignore[typeddict-item]
    if data.get("ProposalVotes") is not None:
        import capo_managedblockchain.types.proposal_vote_list

        out["proposal_votes"] = (
            capo_managedblockchain.types.proposal_vote_list._deserialize_json(
                data["ProposalVotes"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
