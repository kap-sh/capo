"""Generated from Smithy shape ``com.amazonaws.continuum#ListSupplyChainPoliciesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_continuum.types.next_token
    import capo_continuum.types.supply_chain_policy_type


class ListSupplyChainPoliciesRequest(TypedDict, closed=True):
    policy_type: NotRequired[
        "capo_continuum.types.supply_chain_policy_type.SupplyChainPolicyType"
    ]
    """<p>Filters the response by policy ownership. When omitted, both customer-managed and service-managed policies are returned.</p>"""
    max_results: NotRequired["int"]
    """<p>The maximum number of policies to return, from 1 to 100.</p>"""
    next_token: NotRequired["capo_continuum.types.next_token.NextToken"]
    """<p>The token returned by a previous call, to get the next page of policies.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListSupplyChainPoliciesRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListSupplyChainPoliciesRequest:
    out: ListSupplyChainPoliciesRequest = {}  # type: ignore[typeddict-item]
    if data.get("policyType") is not None:
        import capo_continuum.types.supply_chain_policy_type

        out["policy_type"] = (
            capo_continuum.types.supply_chain_policy_type.deserialize_json(
                data["policyType"]
            )
        )
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
