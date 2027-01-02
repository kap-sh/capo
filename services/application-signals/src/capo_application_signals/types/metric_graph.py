"""Generated from Smithy shape ``com.amazonaws.applicationsignals#MetricGraph``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_application_signals.types.metric_data_queries


class MetricGraph(TypedDict, closed=True):
    metric_data_queries: NotRequired[
        "capo_application_signals.types.metric_data_queries.MetricDataQueries"
    ]
    """<p>An array of metric data queries that define the metrics to be retrieved and analyzed as part of the audit finding context.</p>"""
    start_time: NotRequired["datetime.datetime"]
    """<p>The start time for the metric data included in this graph. When used in a raw HTTP Query API, it is formatted as epoch time in seconds.</p>"""
    end_time: NotRequired["datetime.datetime"]
    """<p>The end time for the metric data included in this graph. When used in a raw HTTP Query API, it is formatted as epoch time in seconds.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> MetricGraph:
    out: MetricGraph = {}  # type: ignore[typeddict-item]
    if data.get("MetricDataQueries") is not None:
        import capo_application_signals.types.metric_data_queries

        out["metric_data_queries"] = (
            capo_application_signals.types.metric_data_queries._deserialize_json(
                data["MetricDataQueries"]
            )
        )
    if data.get("StartTime") is not None:
        import capo_application_signals.types._prelude.timestamp

        out["start_time"] = (
            capo_application_signals.types._prelude.timestamp._deserialize_json(
                data["StartTime"]
            )
        )
    if data.get("EndTime") is not None:
        import capo_application_signals.types._prelude.timestamp

        out["end_time"] = (
            capo_application_signals.types._prelude.timestamp._deserialize_json(
                data["EndTime"]
            )
        )
    return out
