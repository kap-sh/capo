"""Generated from Smithy shape ``com.amazonaws.connectcases#CaseSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connectcases.types.case_summary

CaseSummaryList: TypeAlias = list["capo_connectcases.types.case_summary.CaseSummary"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CaseSummaryList:
    import capo_connectcases.types.case_summary

    out: CaseSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connectcases.types.case_summary._deserialize_json(item))
    return out
