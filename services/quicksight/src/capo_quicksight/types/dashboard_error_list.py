"""Generated from Smithy shape ``com.amazonaws.quicksight#DashboardErrorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.dashboard_error

DashboardErrorList: TypeAlias = list[
    "capo_quicksight.types.dashboard_error.DashboardError"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DashboardErrorList:
    import capo_quicksight.types.dashboard_error

    out: DashboardErrorList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_quicksight.types.dashboard_error._deserialize_json(item))
    return out
