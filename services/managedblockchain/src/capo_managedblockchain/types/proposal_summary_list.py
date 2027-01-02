"""Generated from Smithy shape ``com.amazonaws.managedblockchain#ProposalSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_managedblockchain.types.proposal_summary

ProposalSummaryList: TypeAlias = list[
    "capo_managedblockchain.types.proposal_summary.ProposalSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ProposalSummaryList:
    import capo_managedblockchain.types.proposal_summary

    out: ProposalSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_managedblockchain.types.proposal_summary._deserialize_json(item)
        )
    return out
