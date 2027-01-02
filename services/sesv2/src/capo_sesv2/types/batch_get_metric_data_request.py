"""Generated from Smithy shape ``com.amazonaws.sesv2#BatchGetMetricDataRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.batch_get_metric_data_queries


class BatchGetMetricDataRequest(TypedDict, closed=True):
    queries: "capo_sesv2.types.batch_get_metric_data_queries.BatchGetMetricDataQueries"
    """<p>A list of queries for metrics to be retrieved.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: BatchGetMetricDataRequest) -> dict:
    out: dict = {}
    import capo_sesv2.types.batch_get_metric_data_queries

    out["Queries"] = capo_sesv2.types.batch_get_metric_data_queries._serialize_json(
        value["queries"]
    )
    return out
