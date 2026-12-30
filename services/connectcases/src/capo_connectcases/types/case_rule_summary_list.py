"""Generated from Smithy shape ``com.amazonaws.connectcases#CaseRuleSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connectcases.types.case_rule_summary

CaseRuleSummaryList: TypeAlias = list[
    "capo_connectcases.types.case_rule_summary.CaseRuleSummary"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> CaseRuleSummaryList:
    import capo_connectcases.types.case_rule_summary

    out: CaseRuleSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connectcases.types.case_rule_summary.deserialize_json(item))
    return out
