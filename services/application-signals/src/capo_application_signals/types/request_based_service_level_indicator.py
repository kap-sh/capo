"""Generated from Smithy shape ``com.amazonaws.applicationsignals#RequestBasedServiceLevelIndicator``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_application_signals.errors import DeserializationError

if TYPE_CHECKING:
    import capo_application_signals.types.request_based_service_level_indicator_metric
    import capo_application_signals.types.service_level_indicator_comparison_operator
    import capo_application_signals.types.service_level_indicator_metric_threshold


class RequestBasedServiceLevelIndicator(TypedDict, closed=True):
    request_based_sli_metric: "capo_application_signals.types.request_based_service_level_indicator_metric.RequestBasedServiceLevelIndicatorMetric"
    """<p>A structure that contains information about the metric that the SLO monitors. </p>"""
    metric_threshold: NotRequired[
        "capo_application_signals.types.service_level_indicator_metric_threshold.ServiceLevelIndicatorMetricThreshold"
    ]
    """<p>This value is the threshold that the observed metric values of the SLI metric are compared to.</p>"""
    comparison_operator: NotRequired[
        "capo_application_signals.types.service_level_indicator_comparison_operator.ServiceLevelIndicatorComparisonOperator"
    ]
    """<p>The arithmetic operation used when comparing the specified metric to the threshold.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RequestBasedServiceLevelIndicator:
    out: RequestBasedServiceLevelIndicator = {}  # type: ignore[typeddict-item]
    if data.get("RequestBasedSliMetric") is not None:
        import capo_application_signals.types.request_based_service_level_indicator_metric

        out["request_based_sli_metric"] = (
            capo_application_signals.types.request_based_service_level_indicator_metric._deserialize_json(
                data["RequestBasedSliMetric"]
            )
        )
    else:
        raise DeserializationError(
            "RequestBasedServiceLevelIndicator.request_based_sli_metric required"
        )
    if data.get("MetricThreshold") is not None:
        out["metric_threshold"] = float(data["MetricThreshold"])
    if data.get("ComparisonOperator") is not None:
        import capo_application_signals.types.service_level_indicator_comparison_operator

        out["comparison_operator"] = (
            capo_application_signals.types.service_level_indicator_comparison_operator._deserialize_json(
                data["ComparisonOperator"]
            )
        )
    return out
