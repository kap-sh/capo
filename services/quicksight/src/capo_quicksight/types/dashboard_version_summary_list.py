"""Generated from Smithy shape ``com.amazonaws.quicksight#DashboardVersionSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.dashboard_version_summary

DashboardVersionSummaryList: TypeAlias = list[
    "capo_quicksight.types.dashboard_version_summary.DashboardVersionSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DashboardVersionSummaryList:
    import capo_quicksight.types.dashboard_version_summary

    out: DashboardVersionSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_quicksight.types.dashboard_version_summary._deserialize_json(item)
        )
    return out
