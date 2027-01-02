"""Generated from Smithy shape ``com.amazonaws.managedblockchain#GetProposalOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_managedblockchain.types.proposal


class GetProposalOutput(TypedDict, closed=True):
    proposal: NotRequired["capo_managedblockchain.types.proposal.Proposal"]
    """<p>Information about a proposal.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetProposalOutput:
    out: GetProposalOutput = {}  # type: ignore[typeddict-item]
    if data.get("Proposal") is not None:
        import capo_managedblockchain.types.proposal

        out["proposal"] = capo_managedblockchain.types.proposal._deserialize_json(
            data["Proposal"]
        )
    return out
