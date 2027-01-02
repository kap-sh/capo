"""Generated from Smithy shape ``com.amazonaws.iot#GetPolicyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iot.types.policy_name


class GetPolicyRequest(TypedDict, closed=True):
    policy_name: "capo_iot.types.policy_name.PolicyName"
    """<p>The name of the policy.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetPolicyRequest) -> dict:
    out: dict = {}
    return out
