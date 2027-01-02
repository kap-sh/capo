"""Generated from Smithy shape ``com.amazonaws.sagemaker#NcclMetrics``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.nccl_metric_level


class NcclMetrics(TypedDict, closed=True):
    metric_level: NotRequired["capo_sagemaker.types.nccl_metric_level.NcclMetricLevel"]
    """<p>Whether to collect NCCL metrics. Valid values:</p> <ul> <li> <p> <code>DISABLED</code>: Don't collect NCCL metrics.</p> </li> <li> <p> <code>ENABLED</code>: Collect NCCL metrics.</p> </li> </ul>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: NcclMetrics) -> dict:
    out: dict = {}
    if "metric_level" in value:
        import capo_sagemaker.types.nccl_metric_level

        out["MetricLevel"] = (
            capo_sagemaker.types.nccl_metric_level._serialize_aws_json_1_1(
                value["metric_level"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> NcclMetrics:
    out: NcclMetrics = {}  # type: ignore[typeddict-item]
    if data.get("MetricLevel") is not None:
        import capo_sagemaker.types.nccl_metric_level

        out["metric_level"] = (
            capo_sagemaker.types.nccl_metric_level._deserialize_aws_json_1_1(
                data["MetricLevel"]
            )
        )
    return out
