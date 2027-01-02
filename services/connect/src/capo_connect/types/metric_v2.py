"""Generated from Smithy shape ``com.amazonaws.connect#MetricV2``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.metric_filters_v2_list
    import capo_connect.types.metric_id
    import capo_connect.types.metric_name_v2
    import capo_connect.types.threshold_collections


class MetricV2(TypedDict, closed=True):
    name: NotRequired["capo_connect.types.metric_name_v2.MetricNameV2"]
    """<p>The name of the metric.</p>"""
    threshold: NotRequired[
        "capo_connect.types.threshold_collections.ThresholdCollections"
    ]
    """<p>Contains information about the threshold for service level metrics.</p>"""
    metric_id: NotRequired["capo_connect.types.metric_id.MetricId"]
    """<p>Historical metrics or custom metrics can be referenced via this field. This field is a valid Connect Customer Arn or a UUID</p>"""
    metric_filters: NotRequired[
        "capo_connect.types.metric_filters_v2_list.MetricFiltersV2List"
    ]
    """<p>Contains the filters to be used when returning data.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: MetricV2) -> dict:
    out: dict = {}
    if "name" in value:
        out["Name"] = value["name"]
    if "threshold" in value:
        import capo_connect.types.threshold_collections

        out["Threshold"] = capo_connect.types.threshold_collections._serialize_json(
            value["threshold"]
        )
    if "metric_id" in value:
        out["MetricId"] = value["metric_id"]
    if "metric_filters" in value:
        import capo_connect.types.metric_filters_v2_list

        out["MetricFilters"] = (
            capo_connect.types.metric_filters_v2_list._serialize_json(
                value["metric_filters"]
            )
        )
    return out


def _deserialize_json(data: dict) -> MetricV2:
    out: MetricV2 = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Threshold") is not None:
        import capo_connect.types.threshold_collections

        out["threshold"] = capo_connect.types.threshold_collections._deserialize_json(
            data["Threshold"]
        )
    if data.get("MetricId") is not None:
        out["metric_id"] = data["MetricId"]
    if data.get("MetricFilters") is not None:
        import capo_connect.types.metric_filters_v2_list

        out["metric_filters"] = (
            capo_connect.types.metric_filters_v2_list._deserialize_json(
                data["MetricFilters"]
            )
        )
    return out
