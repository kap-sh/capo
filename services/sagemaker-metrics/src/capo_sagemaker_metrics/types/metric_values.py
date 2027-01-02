"""Generated from Smithy shape ``com.amazonaws.sagemakermetrics#MetricValues``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker_metrics.types.double

MetricValues: TypeAlias = list["capo_sagemaker_metrics.types.double.Double"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> MetricValues:
    return [float(item) for item in data if item is not None]
