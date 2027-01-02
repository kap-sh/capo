"""Generated from Smithy shape ``com.amazonaws.connectcases#BatchGetCaseRuleList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connectcases.types.get_case_rule_response

BatchGetCaseRuleList: TypeAlias = list[
    "capo_connectcases.types.get_case_rule_response.GetCaseRuleResponse"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BatchGetCaseRuleList:
    import capo_connectcases.types.get_case_rule_response

    out: BatchGetCaseRuleList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_connectcases.types.get_case_rule_response._deserialize_json(item)
        )
    return out
