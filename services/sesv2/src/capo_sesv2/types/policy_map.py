"""Generated from Smithy shape ``com.amazonaws.sesv2#PolicyMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sesv2.types.policy
    import capo_sesv2.types.policy_name

PolicyMap: TypeAlias = dict[
    "capo_sesv2.types.policy_name.PolicyName", "capo_sesv2.types.policy.Policy"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PolicyMap:
    out: PolicyMap = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
