"""Generated from Smithy shape ``com.amazonaws.managedblockchain#CreateProposalOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_managedblockchain.types.resource_id_string


class CreateProposalOutput(TypedDict, closed=True):
    proposal_id: NotRequired[
        "capo_managedblockchain.types.resource_id_string.ResourceIdString"
    ]
    """<p>The unique identifier of the proposal.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateProposalOutput:
    out: CreateProposalOutput = {}  # type: ignore[typeddict-item]
    if data.get("ProposalId") is not None:
        out["proposal_id"] = data["ProposalId"]
    return out
