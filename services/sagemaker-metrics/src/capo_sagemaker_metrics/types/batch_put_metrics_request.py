"""Generated from Smithy shape ``com.amazonaws.sagemakermetrics#BatchPutMetricsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker_metrics.types.experiment_entity_name
    import capo_sagemaker_metrics.types.raw_metric_data_list


class BatchPutMetricsRequest(TypedDict, closed=True):
    trial_component_name: NotRequired[
        "capo_sagemaker_metrics.types.experiment_entity_name.ExperimentEntityName"
    ]
    """<p>The name of the Trial Component to associate with the metrics. The Trial Component name must be entirely lowercase.</p>"""
    metric_data: NotRequired[
        "capo_sagemaker_metrics.types.raw_metric_data_list.RawMetricDataList"
    ]
    """<p>A list of raw metric values to put.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: BatchPutMetricsRequest) -> dict:
    out: dict = {}
    if "trial_component_name" in value:
        out["TrialComponentName"] = value["trial_component_name"]
    if "metric_data" in value:
        import capo_sagemaker_metrics.types.raw_metric_data_list

        out["MetricData"] = (
            capo_sagemaker_metrics.types.raw_metric_data_list._serialize_json(
                value["metric_data"]
            )
        )
    return out
