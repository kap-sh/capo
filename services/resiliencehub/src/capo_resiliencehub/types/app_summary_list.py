"""Generated from Smithy shape ``com.amazonaws.resiliencehub#AppSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_resiliencehub.types.app_summary

AppSummaryList: TypeAlias = list["capo_resiliencehub.types.app_summary.AppSummary"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AppSummaryList:
    import capo_resiliencehub.types.app_summary

    out: AppSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_resiliencehub.types.app_summary._deserialize_json(item))
    return out
