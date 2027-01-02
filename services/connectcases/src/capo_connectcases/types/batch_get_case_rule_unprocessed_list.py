"""Generated from Smithy shape ``com.amazonaws.connectcases#BatchGetCaseRuleUnprocessedList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connectcases.types.case_rule_id

BatchGetCaseRuleUnprocessedList: TypeAlias = list[
    "capo_connectcases.types.case_rule_id.CaseRuleId"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BatchGetCaseRuleUnprocessedList:
    return [item for item in data if item is not None]
