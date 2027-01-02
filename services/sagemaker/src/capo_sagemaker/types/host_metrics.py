"""Generated from Smithy shape ``com.amazonaws.sagemaker#HostMetrics``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.host_metric_level


class HostMetrics(TypedDict, closed=True):
    metric_level: NotRequired["capo_sagemaker.types.host_metric_level.HostMetricLevel"]
    """<p>The level of host metrics to collect. Valid values:</p> <ul> <li> <p> <code>DISABLED</code>: Don't collect host metrics.</p> </li> <li> <p> <code>BASIC</code>: Collect CPU, memory, and disk I/O metrics.</p> </li> <li> <p> <code>ADVANCED</code>: Collect the basic set and additional host metrics.</p> </li> </ul>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: HostMetrics) -> dict:
    out: dict = {}
    if "metric_level" in value:
        import capo_sagemaker.types.host_metric_level

        out["MetricLevel"] = (
            capo_sagemaker.types.host_metric_level._serialize_aws_json_1_1(
                value["metric_level"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> HostMetrics:
    out: HostMetrics = {}  # type: ignore[typeddict-item]
    if data.get("MetricLevel") is not None:
        import capo_sagemaker.types.host_metric_level

        out["metric_level"] = (
            capo_sagemaker.types.host_metric_level._deserialize_aws_json_1_1(
                data["MetricLevel"]
            )
        )
    return out
