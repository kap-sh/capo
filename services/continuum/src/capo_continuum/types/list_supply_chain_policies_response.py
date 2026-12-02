"""Generated from Smithy shape ``com.amazonaws.continuum#ListSupplyChainPoliciesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_continuum.types.next_token
    import capo_continuum.types.policy_list


class ListSupplyChainPoliciesResponse(TypedDict, closed=True):
    policies: "capo_continuum.types.policy_list.PolicyList"
    """<p>The policies, one entry per policy.</p>"""
    next_token: NotRequired["capo_continuum.types.next_token.NextToken"]
    """<p>The token to pass in the next call to get the next page of policies. Absent when there are no more policies.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListSupplyChainPoliciesResponse) -> dict:
    out: dict = {}
    import capo_continuum.types.policy_list

    out["policies"] = capo_continuum.types.policy_list.serialize_json(value["policies"])
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


def deserialize_json(data: dict) -> ListSupplyChainPoliciesResponse:
    out: ListSupplyChainPoliciesResponse = {}  # type: ignore[typeddict-item]
    if data.get("policies") is not None:
        import capo_continuum.types.policy_list

        out["policies"] = capo_continuum.types.policy_list.deserialize_json(
            data["policies"]
        )
    else:
        out["policies"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
