"""Generated from Smithy shape ``com.amazonaws.continuum#GetSupplyChainPolicyExceptionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_continuum.types.policy_exception_id


class GetSupplyChainPolicyExceptionRequest(TypedDict, closed=True):
    id: "capo_continuum.types.policy_exception_id.PolicyExceptionId"
    """<p>The ID of the policy exception.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetSupplyChainPolicyExceptionRequest) -> dict:
    out: dict = {}
    return out
