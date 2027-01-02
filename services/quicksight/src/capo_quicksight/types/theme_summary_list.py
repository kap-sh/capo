"""Generated from Smithy shape ``com.amazonaws.quicksight#ThemeSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.theme_summary

ThemeSummaryList: TypeAlias = list["capo_quicksight.types.theme_summary.ThemeSummary"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ThemeSummaryList:
    import capo_quicksight.types.theme_summary

    out: ThemeSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_quicksight.types.theme_summary._deserialize_json(item))
    return out
