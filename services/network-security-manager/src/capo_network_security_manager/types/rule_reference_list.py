"""Generated from Smithy shape ``com.amazonaws.networksecuritymanager#RuleReferenceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_network_security_manager.types.rule_reference

RuleReferenceList: TypeAlias = list[
    "capo_network_security_manager.types.rule_reference.RuleReference"
]


# --- restJson1 ser/de ---
def _serialize_json(value: RuleReferenceList) -> list:
    import capo_network_security_manager.types.rule_reference

    out: list = []
    for item in value:
        out.append(
            capo_network_security_manager.types.rule_reference._serialize_json(item)
        )
    return out
