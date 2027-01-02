"""Generated from Smithy shape ``com.amazonaws.mpa#StartApprovalTeamBaselineApproverIds``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mpa.types.participant_id

StartApprovalTeamBaselineApproverIds: TypeAlias = list[
    "capo_mpa.types.participant_id.ParticipantId"
]


# --- restJson1 ser/de ---
def _serialize_json(value: StartApprovalTeamBaselineApproverIds) -> list:
    return list(value)
