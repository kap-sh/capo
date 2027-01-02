"""Generated from Smithy shape ``com.amazonaws.deadline#DisassociateMemberFromFarmRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_deadline.types.farm_id
    import capo_deadline.types.identity_center_principal_id


class DisassociateMemberFromFarmRequest(TypedDict, closed=True):
    farm_id: "capo_deadline.types.farm_id.FarmId"
    """The farm ID of the farm to disassociate from the member."""
    principal_id: (
        "capo_deadline.types.identity_center_principal_id.IdentityCenterPrincipalId"
    )
    """A member's principal ID to disassociate from a farm."""


# --- restJson1 ser/de ---
def _serialize_json(value: DisassociateMemberFromFarmRequest) -> dict:
    out: dict = {}
    return out
