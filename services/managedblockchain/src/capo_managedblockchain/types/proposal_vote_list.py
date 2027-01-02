"""Generated from Smithy shape ``com.amazonaws.managedblockchain#ProposalVoteList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_managedblockchain.types.vote_summary

ProposalVoteList: TypeAlias = list[
    "capo_managedblockchain.types.vote_summary.VoteSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ProposalVoteList:
    import capo_managedblockchain.types.vote_summary

    out: ProposalVoteList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_managedblockchain.types.vote_summary._deserialize_json(item))
    return out
