"""Generated from Smithy shape ``com.amazonaws.connect#CurrentMetricSortCriteriaMaxOne``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.current_metric_sort_criteria

CurrentMetricSortCriteriaMaxOne: TypeAlias = list[
    "capo_connect.types.current_metric_sort_criteria.CurrentMetricSortCriteria"
]


# --- restJson1 ser/de ---
def _serialize_json(value: CurrentMetricSortCriteriaMaxOne) -> list:
    import capo_connect.types.current_metric_sort_criteria

    out: list = []
    for item in value:
        out.append(
            capo_connect.types.current_metric_sort_criteria._serialize_json(item)
        )
    return out
