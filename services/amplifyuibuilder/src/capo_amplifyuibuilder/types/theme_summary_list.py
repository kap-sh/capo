"""Generated from Smithy shape ``com.amazonaws.amplifyuibuilder#ThemeSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_amplifyuibuilder.types.theme_summary

ThemeSummaryList: TypeAlias = list[
    "capo_amplifyuibuilder.types.theme_summary.ThemeSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ThemeSummaryList:
    import capo_amplifyuibuilder.types.theme_summary

    out: ThemeSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_amplifyuibuilder.types.theme_summary._deserialize_json(item))
    return out
