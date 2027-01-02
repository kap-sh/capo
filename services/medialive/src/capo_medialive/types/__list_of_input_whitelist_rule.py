"""Generated from Smithy shape ``com.amazonaws.medialive#__listOfInputWhitelistRule``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_medialive.types.input_whitelist_rule

__listOfInputWhitelistRule: TypeAlias = list[
    "capo_medialive.types.input_whitelist_rule.InputWhitelistRule"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfInputWhitelistRule:
    import capo_medialive.types.input_whitelist_rule

    out: __listOfInputWhitelistRule = []
    for item in data:
        if item is None:
            continue
        out.append(capo_medialive.types.input_whitelist_rule._deserialize_json(item))
    return out
