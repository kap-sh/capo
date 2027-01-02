"""Generated from Smithy shape ``com.amazonaws.sagemakermetrics#BatchGetMetricsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker_metrics.types.metric_query_result_list


class BatchGetMetricsResponse(TypedDict, closed=True):
    metric_query_results: NotRequired[
        "capo_sagemaker_metrics.types.metric_query_result_list.MetricQueryResultList"
    ]
    """<p>The results of a query to retrieve training metrics from SageMaker.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BatchGetMetricsResponse:
    out: BatchGetMetricsResponse = {}  # type: ignore[typeddict-item]
    if data.get("MetricQueryResults") is not None:
        import capo_sagemaker_metrics.types.metric_query_result_list

        out["metric_query_results"] = (
            capo_sagemaker_metrics.types.metric_query_result_list._deserialize_json(
                data["MetricQueryResults"]
            )
        )
    return out
