"""Generated from Smithy shape ``com.amazonaws.vpclattice#RuleUpdateSuccessList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_vpc_lattice.types.rule_update_success

RuleUpdateSuccessList: TypeAlias = list[
    "capo_vpc_lattice.types.rule_update_success.RuleUpdateSuccess"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RuleUpdateSuccessList:
    import capo_vpc_lattice.types.rule_update_success

    out: RuleUpdateSuccessList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_vpc_lattice.types.rule_update_success._deserialize_json(item))
    return out
