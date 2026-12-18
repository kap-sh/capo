"""Generated from Smithy shape ``com.amazonaws.continuum#GetSupplyChainPolicyExceptionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_continuum.types.policy_exception_id


class GetSupplyChainPolicyExceptionRequest(TypedDict, closed=True):
    id: "capo_continuum.types.policy_exception_id.PolicyExceptionId"
    """<p>The ID of the policy exception.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetSupplyChainPolicyExceptionRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetSupplyChainPolicyExceptionRequest:
    out: GetSupplyChainPolicyExceptionRequest = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    else:
        out["id"] = ""
    return out
