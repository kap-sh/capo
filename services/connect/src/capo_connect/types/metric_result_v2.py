"""Generated from Smithy shape ``com.amazonaws.connect#MetricResultV2``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.dimensions_v2_map
    import capo_connect.types.metric_data_collections_v2
    import capo_connect.types.metric_interval
    import capo_connect.types.metric_result_type


class MetricResultV2(TypedDict, closed=True):
    metric_result_type: NotRequired[
        "capo_connect.types.metric_result_type.MetricResultType"
    ]
    """<p>The type of the result. <code>INTERVAL</code> means that the result covers the time range from <code>StartTime</code> to <code>EndTime</code>. <code>SNAPSHOT</code> means that the result is the value at one timestamp from <code>SnapshotTimes</code>.</p> <p>Valid values: <code>INTERVAL</code> | <code>SNAPSHOT</code> </p>"""
    dimensions: NotRequired["capo_connect.types.dimensions_v2_map.DimensionsV2Map"]
    """<p>The dimension for the metrics.</p>"""
    metric_interval: NotRequired["capo_connect.types.metric_interval.MetricInterval"]
    """<p>The interval period with the start and end time for the metrics. For a result with a <code>MetricResultType</code> of <code>SNAPSHOT</code>, <code>StartTime</code> and <code>EndTime</code> both equal the snapshot time.</p>"""
    collections: NotRequired[
        "capo_connect.types.metric_data_collections_v2.MetricDataCollectionsV2"
    ]
    """<p>The set of metrics.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> MetricResultV2:
    out: MetricResultV2 = {}  # type: ignore[typeddict-item]
    if data.get("MetricResultType") is not None:
        import capo_connect.types.metric_result_type

        out["metric_result_type"] = (
            capo_connect.types.metric_result_type._deserialize_json(
                data["MetricResultType"]
            )
        )
    if data.get("Dimensions") is not None:
        import capo_connect.types.dimensions_v2_map

        out["dimensions"] = capo_connect.types.dimensions_v2_map._deserialize_json(
            data["Dimensions"]
        )
    if data.get("MetricInterval") is not None:
        import capo_connect.types.metric_interval

        out["metric_interval"] = capo_connect.types.metric_interval._deserialize_json(
            data["MetricInterval"]
        )
    if data.get("Collections") is not None:
        import capo_connect.types.metric_data_collections_v2

        out["collections"] = (
            capo_connect.types.metric_data_collections_v2._deserialize_json(
                data["Collections"]
            )
        )
    return out
