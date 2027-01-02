"""Generated from Smithy shape ``com.amazonaws.networkmanager#NatRuleList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_networkmanager.types.nat_rule

NatRuleList: TypeAlias = list["capo_networkmanager.types.nat_rule.NatRule"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> NatRuleList:
    import capo_networkmanager.types.nat_rule

    out: NatRuleList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_networkmanager.types.nat_rule._deserialize_json(item))
    return out
