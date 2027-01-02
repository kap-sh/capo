"""Generated from Smithy shape ``com.amazonaws.connectcases#BatchGetCaseRuleErrorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connectcases.types.case_rule_error

BatchGetCaseRuleErrorList: TypeAlias = list[
    "capo_connectcases.types.case_rule_error.CaseRuleError"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BatchGetCaseRuleErrorList:
    import capo_connectcases.types.case_rule_error

    out: BatchGetCaseRuleErrorList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connectcases.types.case_rule_error._deserialize_json(item))
    return out
