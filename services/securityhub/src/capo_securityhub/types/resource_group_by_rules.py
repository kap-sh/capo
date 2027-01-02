"""Generated from Smithy shape ``com.amazonaws.securityhub#ResourceGroupByRules``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.resource_group_by_rule

ResourceGroupByRules: TypeAlias = list[
    "capo_securityhub.types.resource_group_by_rule.ResourceGroupByRule"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ResourceGroupByRules) -> list:
    import capo_securityhub.types.resource_group_by_rule

    out: list = []
    for item in value:
        out.append(capo_securityhub.types.resource_group_by_rule._serialize_json(item))
    return out
