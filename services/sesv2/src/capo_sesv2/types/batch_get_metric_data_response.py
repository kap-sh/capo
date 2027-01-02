"""Generated from Smithy shape ``com.amazonaws.sesv2#BatchGetMetricDataResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.metric_data_error_list
    import capo_sesv2.types.metric_data_result_list


class BatchGetMetricDataResponse(TypedDict, closed=True):
    results: NotRequired[
        "capo_sesv2.types.metric_data_result_list.MetricDataResultList"
    ]
    """<p>A list of successfully retrieved <code>MetricDataResult</code>.</p>"""
    errors: NotRequired["capo_sesv2.types.metric_data_error_list.MetricDataErrorList"]
    """<p>A list of <code>MetricDataError</code> encountered while processing your metric data batch request.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BatchGetMetricDataResponse:
    out: BatchGetMetricDataResponse = {}  # type: ignore[typeddict-item]
    if data.get("Results") is not None:
        import capo_sesv2.types.metric_data_result_list

        out["results"] = capo_sesv2.types.metric_data_result_list._deserialize_json(
            data["Results"]
        )
    if data.get("Errors") is not None:
        import capo_sesv2.types.metric_data_error_list

        out["errors"] = capo_sesv2.types.metric_data_error_list._deserialize_json(
            data["Errors"]
        )
    return out
