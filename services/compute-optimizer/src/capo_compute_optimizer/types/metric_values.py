"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#MetricValues``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_compute_optimizer.types.metric_value

MetricValues: TypeAlias = list["capo_compute_optimizer.types.metric_value.MetricValue"]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> MetricValues:
    return [float(item) for item in data if item is not None]


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> MetricValues:
    return [float(item) for item in data if item is not None]
