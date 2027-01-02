"""Generated from Smithy shape ``com.amazonaws.securityhub#RuleGroupSourceStatelessRuleMatchAttributesProtocolsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.integer

RuleGroupSourceStatelessRuleMatchAttributesProtocolsList: TypeAlias = list[
    "capo_securityhub.types.integer.Integer"
]


# --- restJson1 ser/de ---
def _serialize_json(
    value: RuleGroupSourceStatelessRuleMatchAttributesProtocolsList,
) -> list:
    return list(value)


def _deserialize_json(
    data: list,
) -> RuleGroupSourceStatelessRuleMatchAttributesProtocolsList:
    return [item for item in data if item is not None]
