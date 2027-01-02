"""Generated from Smithy shape ``com.amazonaws.continuum#UpdateSupplyChainPolicyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_continuum.types.policy_id
    import capo_continuum.types.supply_chain_policy


class UpdateSupplyChainPolicyRequest(TypedDict, closed=True):
    id: "capo_continuum.types.policy_id.PolicyId"
    """<p>The ID of the policy to update.</p>"""
    policy: "capo_continuum.types.supply_chain_policy.SupplyChainPolicy"
    """<p>The updated policy. The name must match the existing name, and the rules must include every existing rule ID.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateSupplyChainPolicyRequest) -> dict:
    out: dict = {}
    import capo_continuum.types.supply_chain_policy

    out["policy"] = capo_continuum.types.supply_chain_policy._serialize_json(
        value["policy"]
    )
    return out
