"""Generated from Smithy shape ``com.amazonaws.connect#AnalyticsWidgetSortOrder``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.analytics_widget_sort_direction
    import capo_connect.types.metric_alias


class AnalyticsWidgetSortOrder(TypedDict, closed=True):
    metric_alias: NotRequired["capo_connect.types.metric_alias.MetricAlias"]
    """<p>The alias of the metric to sort by.</p>"""
    direction: NotRequired[
        "capo_connect.types.analytics_widget_sort_direction.AnalyticsWidgetSortDirection"
    ]
    """<p>The sort direction. Valid values: <code>ASC</code> | <code>DESC</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AnalyticsWidgetSortOrder) -> dict:
    out: dict = {}
    if "metric_alias" in value:
        out["MetricAlias"] = value["metric_alias"]
    if "direction" in value:
        import capo_connect.types.analytics_widget_sort_direction

        out["Direction"] = (
            capo_connect.types.analytics_widget_sort_direction._serialize_json(
                value["direction"]
            )
        )
    return out


def _deserialize_json(data: dict) -> AnalyticsWidgetSortOrder:
    out: AnalyticsWidgetSortOrder = {}  # type: ignore[typeddict-item]
    if data.get("MetricAlias") is not None:
        out["metric_alias"] = data["MetricAlias"]
    if data.get("Direction") is not None:
        import capo_connect.types.analytics_widget_sort_direction

        out["direction"] = (
            capo_connect.types.analytics_widget_sort_direction._deserialize_json(
                data["Direction"]
            )
        )
    return out
