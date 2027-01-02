"""Generated from Smithy shape ``com.amazonaws.managedblockchain#ListProposalsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_managedblockchain.types.pagination_token
    import capo_managedblockchain.types.proposal_summary_list


class ListProposalsOutput(TypedDict, closed=True):
    proposals: NotRequired[
        "capo_managedblockchain.types.proposal_summary_list.ProposalSummaryList"
    ]
    """<p>The summary of each proposal made on the network.</p>"""
    next_token: NotRequired[
        "capo_managedblockchain.types.pagination_token.PaginationToken"
    ]
    """<p>The pagination token that indicates the next set of results to retrieve.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListProposalsOutput:
    out: ListProposalsOutput = {}  # type: ignore[typeddict-item]
    if data.get("Proposals") is not None:
        import capo_managedblockchain.types.proposal_summary_list

        out["proposals"] = (
            capo_managedblockchain.types.proposal_summary_list._deserialize_json(
                data["Proposals"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
