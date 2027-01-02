"""Generated from Smithy shape ``com.amazonaws.servicequotas#MetricDimensionsMapDefinition``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_service_quotas.types.metric_dimension_name
    import capo_service_quotas.types.metric_dimension_value

MetricDimensionsMapDefinition: TypeAlias = dict[
    "capo_service_quotas.types.metric_dimension_name.MetricDimensionName",
    "capo_service_quotas.types.metric_dimension_value.MetricDimensionValue",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> MetricDimensionsMapDefinition:
    out: MetricDimensionsMapDefinition = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
