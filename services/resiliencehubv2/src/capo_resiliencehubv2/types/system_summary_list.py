"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#SystemSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.system_summary

SystemSummaryList: TypeAlias = list[
    "capo_resiliencehubv2.types.system_summary.SystemSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SystemSummaryList:
    import capo_resiliencehubv2.types.system_summary

    out: SystemSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_resiliencehubv2.types.system_summary._deserialize_json(item))
    return out
