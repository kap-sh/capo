"""Generated from Smithy shape ``com.amazonaws.quicksight#PolicyPrincipalList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.policy_principal

PolicyPrincipalList: TypeAlias = list[
    "capo_quicksight.types.policy_principal.PolicyPrincipal"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> PolicyPrincipalList:
    import capo_quicksight.types.policy_principal

    out: PolicyPrincipalList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_quicksight.types.policy_principal._deserialize_json(item))
    return out
