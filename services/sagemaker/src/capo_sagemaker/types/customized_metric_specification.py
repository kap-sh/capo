"""Generated from Smithy shape ``com.amazonaws.sagemaker#CustomizedMetricSpecification``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.statistic
    import capo_sagemaker.types.string


class CustomizedMetricSpecification(TypedDict, closed=True):
    metric_name: NotRequired["capo_sagemaker.types.string.String"]
    """<p>The name of the customized metric.</p>"""
    namespace: NotRequired["capo_sagemaker.types.string.String"]
    """<p>The namespace of the customized metric.</p>"""
    statistic: NotRequired["capo_sagemaker.types.statistic.Statistic"]
    """<p>The statistic of the customized metric.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CustomizedMetricSpecification:
    out: CustomizedMetricSpecification = {}  # type: ignore[typeddict-item]
    if data.get("MetricName") is not None:
        out["metric_name"] = data["MetricName"]
    if data.get("Namespace") is not None:
        out["namespace"] = data["Namespace"]
    if data.get("Statistic") is not None:
        import capo_sagemaker.types.statistic

        out["statistic"] = capo_sagemaker.types.statistic._deserialize_aws_json_1_1(
            data["Statistic"]
        )
    return out
