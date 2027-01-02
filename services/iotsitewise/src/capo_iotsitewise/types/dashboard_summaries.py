"""Generated from Smithy shape ``com.amazonaws.iotsitewise#DashboardSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotsitewise.types.dashboard_summary

DashboardSummaries: TypeAlias = list[
    "capo_iotsitewise.types.dashboard_summary.DashboardSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DashboardSummaries:
    import capo_iotsitewise.types.dashboard_summary

    out: DashboardSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iotsitewise.types.dashboard_summary._deserialize_json(item))
    return out
