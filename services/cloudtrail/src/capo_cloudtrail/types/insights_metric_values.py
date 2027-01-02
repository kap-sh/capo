"""Generated from Smithy shape ``com.amazonaws.cloudtrail#InsightsMetricValues``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudtrail.types.double

InsightsMetricValues: TypeAlias = list["capo_cloudtrail.types.double.Double"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> InsightsMetricValues:
    return [float(item) for item in data if item is not None]
