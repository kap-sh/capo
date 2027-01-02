"""Generated from Smithy shape ``com.amazonaws.sagemakermetrics#BatchGetMetricsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker_metrics.types.metric_query_list


class BatchGetMetricsRequest(TypedDict, closed=True):
    metric_queries: NotRequired[
        "capo_sagemaker_metrics.types.metric_query_list.MetricQueryList"
    ]
    """<p>Queries made to retrieve training metrics from SageMaker.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: BatchGetMetricsRequest) -> dict:
    out: dict = {}
    if "metric_queries" in value:
        import capo_sagemaker_metrics.types.metric_query_list

        out["MetricQueries"] = (
            capo_sagemaker_metrics.types.metric_query_list._serialize_json(
                value["metric_queries"]
            )
        )
    return out
