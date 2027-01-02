"""Generated from Smithy shape ``com.amazonaws.quicksight#ThemeVersionSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.theme_version_summary

ThemeVersionSummaryList: TypeAlias = list[
    "capo_quicksight.types.theme_version_summary.ThemeVersionSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ThemeVersionSummaryList:
    import capo_quicksight.types.theme_version_summary

    out: ThemeVersionSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_quicksight.types.theme_version_summary._deserialize_json(item))
    return out
