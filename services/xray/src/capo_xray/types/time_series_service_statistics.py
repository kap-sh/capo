"""Generated from Smithy shape ``com.amazonaws.xray#TimeSeriesServiceStatistics``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_xray.types.edge_statistics
    import capo_xray.types.forecast_statistics
    import capo_xray.types.histogram
    import capo_xray.types.service_statistics
    import capo_xray.types.timestamp


class TimeSeriesServiceStatistics(TypedDict, closed=True):
    timestamp: NotRequired["capo_xray.types.timestamp.Timestamp"]
    """<p>Timestamp of the window for which statistics are aggregated.</p>"""
    edge_summary_statistics: NotRequired[
        "capo_xray.types.edge_statistics.EdgeStatistics"
    ]
    service_summary_statistics: NotRequired[
        "capo_xray.types.service_statistics.ServiceStatistics"
    ]
    service_forecast_statistics: NotRequired[
        "capo_xray.types.forecast_statistics.ForecastStatistics"
    ]
    """<p>The forecasted high and low fault count values.</p>"""
    response_time_histogram: NotRequired["capo_xray.types.histogram.Histogram"]
    """<p>The response time histogram for the selected entities.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> TimeSeriesServiceStatistics:
    out: TimeSeriesServiceStatistics = {}  # type: ignore[typeddict-item]
    if data.get("Timestamp") is not None:
        import capo_xray.types.timestamp

        out["timestamp"] = capo_xray.types.timestamp._deserialize_json(
            data["Timestamp"]
        )
    if data.get("EdgeSummaryStatistics") is not None:
        import capo_xray.types.edge_statistics

        out["edge_summary_statistics"] = (
            capo_xray.types.edge_statistics._deserialize_json(
                data["EdgeSummaryStatistics"]
            )
        )
    if data.get("ServiceSummaryStatistics") is not None:
        import capo_xray.types.service_statistics

        out["service_summary_statistics"] = (
            capo_xray.types.service_statistics._deserialize_json(
                data["ServiceSummaryStatistics"]
            )
        )
    if data.get("ServiceForecastStatistics") is not None:
        import capo_xray.types.forecast_statistics

        out["service_forecast_statistics"] = (
            capo_xray.types.forecast_statistics._deserialize_json(
                data["ServiceForecastStatistics"]
            )
        )
    if data.get("ResponseTimeHistogram") is not None:
        import capo_xray.types.histogram

        out["response_time_histogram"] = capo_xray.types.histogram._deserialize_json(
            data["ResponseTimeHistogram"]
        )
    return out
