"""Generated from Smithy shape ``com.amazonaws.connect#CurrentMetricSortCriteria``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.current_metric_name
    import capo_connect.types.sort_order


class CurrentMetricSortCriteria(TypedDict, closed=True):
    sort_by_metric: NotRequired[
        "capo_connect.types.current_metric_name.CurrentMetricName"
    ]
    sort_order: NotRequired["capo_connect.types.sort_order.SortOrder"]
    """<p>The way to sort.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CurrentMetricSortCriteria) -> dict:
    out: dict = {}
    if "sort_by_metric" in value:
        import capo_connect.types.current_metric_name

        out["SortByMetric"] = capo_connect.types.current_metric_name._serialize_json(
            value["sort_by_metric"]
        )
    if "sort_order" in value:
        import capo_connect.types.sort_order

        out["SortOrder"] = capo_connect.types.sort_order._serialize_json(
            value["sort_order"]
        )
    return out
