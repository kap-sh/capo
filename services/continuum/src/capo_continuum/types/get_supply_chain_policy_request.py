"""Generated from Smithy shape ``com.amazonaws.continuum#GetSupplyChainPolicyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_continuum.types.policy_id


class GetSupplyChainPolicyRequest(TypedDict, closed=True):
    id: "capo_continuum.types.policy_id.PolicyId"
    """<p>The ID of the policy.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetSupplyChainPolicyRequest) -> dict:
    out: dict = {}
    return out
