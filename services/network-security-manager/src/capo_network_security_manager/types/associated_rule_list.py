"""Generated from Smithy shape ``com.amazonaws.networksecuritymanager#AssociatedRuleList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_network_security_manager.types.associated_rule

AssociatedRuleList: TypeAlias = list[
    "capo_network_security_manager.types.associated_rule.AssociatedRule"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AssociatedRuleList:
    import capo_network_security_manager.types.associated_rule

    out: AssociatedRuleList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_network_security_manager.types.associated_rule._deserialize_json(item)
        )
    return out
