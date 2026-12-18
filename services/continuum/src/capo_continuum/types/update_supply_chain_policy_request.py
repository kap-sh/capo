"""Generated from Smithy shape ``com.amazonaws.continuum#UpdateSupplyChainPolicyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_continuum.errors import DeserializationError

if TYPE_CHECKING:
    import capo_continuum.types.policy_id
    import capo_continuum.types.supply_chain_policy


class UpdateSupplyChainPolicyRequest(TypedDict, closed=True):
    id: "capo_continuum.types.policy_id.PolicyId"
    """<p>The ID of the policy to update.</p>"""
    policy: "capo_continuum.types.supply_chain_policy.SupplyChainPolicy"
    """<p>The updated policy. The name must match the existing name, and the rules must include every existing rule ID.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: UpdateSupplyChainPolicyRequest) -> dict:
    out: dict = {}
    import capo_continuum.types.supply_chain_policy

    out["policy"] = capo_continuum.types.supply_chain_policy.serialize_json(
        value["policy"]
    )
    return out


def deserialize_json(data: dict) -> UpdateSupplyChainPolicyRequest:
    out: UpdateSupplyChainPolicyRequest = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    else:
        out["id"] = ""
    if data.get("policy") is not None:
        import capo_continuum.types.supply_chain_policy

        out["policy"] = capo_continuum.types.supply_chain_policy.deserialize_json(
            data["policy"]
        )
    else:
        raise DeserializationError("UpdateSupplyChainPolicyRequest.policy required")
    return out
