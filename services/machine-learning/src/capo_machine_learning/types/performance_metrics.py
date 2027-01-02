"""Generated from Smithy shape ``com.amazonaws.machinelearning#PerformanceMetrics``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_machine_learning.types.performance_metrics_properties


class PerformanceMetrics(TypedDict, closed=True):
    properties: NotRequired[
        "capo_machine_learning.types.performance_metrics_properties.PerformanceMetricsProperties"
    ]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> PerformanceMetrics:
    out: PerformanceMetrics = {}  # type: ignore[typeddict-item]
    if data.get("Properties") is not None:
        import capo_machine_learning.types.performance_metrics_properties

        out["properties"] = (
            capo_machine_learning.types.performance_metrics_properties._deserialize_aws_json_1_1(
                data["Properties"]
            )
        )
    return out
