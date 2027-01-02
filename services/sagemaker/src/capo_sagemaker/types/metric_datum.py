"""Generated from Smithy shape ``com.amazonaws.sagemaker#MetricDatum``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.auto_ml_metric_enum
    import capo_sagemaker.types.auto_ml_metric_extended_enum
    import capo_sagemaker.types.float
    import capo_sagemaker.types.metric_set_source


class MetricDatum(TypedDict, closed=True):
    metric_name: NotRequired[
        "capo_sagemaker.types.auto_ml_metric_enum.AutoMLMetricEnum"
    ]
    """<p>The name of the metric.</p>"""
    standard_metric_name: NotRequired[
        "capo_sagemaker.types.auto_ml_metric_extended_enum.AutoMLMetricExtendedEnum"
    ]
    """<p>The name of the standard metric. </p> <note> <p>For definitions of the standard metrics, see <a href="https://docs.aws.amazon.com/sagemaker/latest/dg/autopilot-model-support-validation.html#autopilot-metrics"> <code>Autopilot candidate metrics</code> </a>.</p> </note>"""
    value: NotRequired["capo_sagemaker.types.float.Float"]
    """<p>The value of the metric.</p>"""
    set: NotRequired["capo_sagemaker.types.metric_set_source.MetricSetSource"]
    """<p>The dataset split from which the AutoML job produced the metric.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> MetricDatum:
    out: MetricDatum = {}  # type: ignore[typeddict-item]
    if data.get("MetricName") is not None:
        import capo_sagemaker.types.auto_ml_metric_enum

        out["metric_name"] = (
            capo_sagemaker.types.auto_ml_metric_enum._deserialize_aws_json_1_1(
                data["MetricName"]
            )
        )
    if data.get("StandardMetricName") is not None:
        import capo_sagemaker.types.auto_ml_metric_extended_enum

        out["standard_metric_name"] = (
            capo_sagemaker.types.auto_ml_metric_extended_enum._deserialize_aws_json_1_1(
                data["StandardMetricName"]
            )
        )
    if data.get("Value") is not None:
        out["value"] = float(data["Value"])
    if data.get("Set") is not None:
        import capo_sagemaker.types.metric_set_source

        out["set"] = capo_sagemaker.types.metric_set_source._deserialize_aws_json_1_1(
            data["Set"]
        )
    return out
