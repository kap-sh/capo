"""Generated from Smithy shape ``com.amazonaws.vpclattice#GetResourcePolicyResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_vpc_lattice.types.policy_string


class GetResourcePolicyResponse(TypedDict, closed=True):
    policy: NotRequired["capo_vpc_lattice.types.policy_string.PolicyString"]
    """<p>An IAM policy.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetResourcePolicyResponse:
    out: GetResourcePolicyResponse = {}  # type: ignore[typeddict-item]
    if data.get("policy") is not None:
        out["policy"] = data["policy"]
    return out
