"""Generated from Smithy shape ``com.amazonaws.servicequotas#MetricInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_service_quotas.types.metric_dimensions_map_definition
    import capo_service_quotas.types.quota_metric_name
    import capo_service_quotas.types.quota_metric_namespace
    import capo_service_quotas.types.statistic


class MetricInfo(TypedDict, closed=True):
    metric_namespace: NotRequired[
        "capo_service_quotas.types.quota_metric_namespace.QuotaMetricNamespace"
    ]
    """<p>The namespace of the metric.</p>"""
    metric_name: NotRequired[
        "capo_service_quotas.types.quota_metric_name.QuotaMetricName"
    ]
    """<p>The name of the metric.</p>"""
    metric_dimensions: NotRequired[
        "capo_service_quotas.types.metric_dimensions_map_definition.MetricDimensionsMapDefinition"
    ]
    """<p>The metric dimension. This is a name/value pair that is part of the identity of a metric.</p>"""
    metric_statistic_recommendation: NotRequired[
        "capo_service_quotas.types.statistic.Statistic"
    ]
    """<p>The metric statistic that we recommend you use when determining quota usage.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> MetricInfo:
    out: MetricInfo = {}  # type: ignore[typeddict-item]
    if data.get("MetricNamespace") is not None:
        out["metric_namespace"] = data["MetricNamespace"]
    if data.get("MetricName") is not None:
        out["metric_name"] = data["MetricName"]
    if data.get("MetricDimensions") is not None:
        import capo_service_quotas.types.metric_dimensions_map_definition

        out["metric_dimensions"] = (
            capo_service_quotas.types.metric_dimensions_map_definition._deserialize_aws_json_1_1(
                data["MetricDimensions"]
            )
        )
    if data.get("MetricStatisticRecommendation") is not None:
        out["metric_statistic_recommendation"] = data["MetricStatisticRecommendation"]
    return out
