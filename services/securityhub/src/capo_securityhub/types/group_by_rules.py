"""Generated from Smithy shape ``com.amazonaws.securityhub#GroupByRules``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.group_by_rule

GroupByRules: TypeAlias = list["capo_securityhub.types.group_by_rule.GroupByRule"]


# --- restJson1 ser/de ---
def _serialize_json(value: GroupByRules) -> list:
    import capo_securityhub.types.group_by_rule

    out: list = []
    for item in value:
        out.append(capo_securityhub.types.group_by_rule._serialize_json(item))
    return out
