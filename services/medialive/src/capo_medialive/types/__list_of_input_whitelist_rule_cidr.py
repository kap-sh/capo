"""Generated from Smithy shape ``com.amazonaws.medialive#__listOfInputWhitelistRuleCidr``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_medialive.types.input_whitelist_rule_cidr

__listOfInputWhitelistRuleCidr: TypeAlias = list[
    "capo_medialive.types.input_whitelist_rule_cidr.InputWhitelistRuleCidr"
]


# --- restJson1 ser/de ---
def _serialize_json(value: __listOfInputWhitelistRuleCidr) -> list:
    import capo_medialive.types.input_whitelist_rule_cidr

    out: list = []
    for item in value:
        out.append(capo_medialive.types.input_whitelist_rule_cidr._serialize_json(item))
    return out
