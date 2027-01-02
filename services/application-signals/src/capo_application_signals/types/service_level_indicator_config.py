"""Generated from Smithy shape ``com.amazonaws.applicationsignals#ServiceLevelIndicatorConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_application_signals.types.service_level_indicator_comparison_operator
    import capo_application_signals.types.service_level_indicator_metric_config
    import capo_application_signals.types.service_level_indicator_metric_threshold


class ServiceLevelIndicatorConfig(TypedDict, closed=True):
    sli_metric_config: "capo_application_signals.types.service_level_indicator_metric_config.ServiceLevelIndicatorMetricConfig"
    """<p>Use this structure to specify the metric to be used for the SLO.</p>"""
    metric_threshold: "capo_application_signals.types.service_level_indicator_metric_threshold.ServiceLevelIndicatorMetricThreshold"
    """<p>This parameter is used only when a request-based SLO tracks the <code>Latency</code> metric. Specify the threshold value that the observed <code>Latency</code> metric values are to be compared to.</p> <p>This is not required if <code>CreateRecommendedSlo</code> is set to <code>true</code>.</p>"""
    comparison_operator: "capo_application_signals.types.service_level_indicator_comparison_operator.ServiceLevelIndicatorComparisonOperator"
    """<p>The arithmetic operation to use when comparing the specified metric to the threshold.</p> <p>This is not required if <code>CreateRecommendedSlo</code> is set to <code>true</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ServiceLevelIndicatorConfig) -> dict:
    out: dict = {}
    import capo_application_signals.types.service_level_indicator_metric_config

    out["SliMetricConfig"] = (
        capo_application_signals.types.service_level_indicator_metric_config._serialize_json(
            value["sli_metric_config"]
        )
    )
    out["MetricThreshold"] = (
        "NaN"
        if value.get("metric_threshold", 0) != value.get("metric_threshold", 0)
        else "Infinity"
        if value.get("metric_threshold", 0) == float("inf")
        else "-Infinity"
        if value.get("metric_threshold", 0) == float("-inf")
        else value.get("metric_threshold", 0)
    )
    import capo_application_signals.types.service_level_indicator_comparison_operator

    out["ComparisonOperator"] = (
        capo_application_signals.types.service_level_indicator_comparison_operator._serialize_json(
            value.get("comparison_operator", "LessThan")
        )
    )
    return out
