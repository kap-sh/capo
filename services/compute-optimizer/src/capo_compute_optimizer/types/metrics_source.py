"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#MetricsSource``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_compute_optimizer.types.metric_source

MetricsSource: TypeAlias = list[
    "capo_compute_optimizer.types.metric_source.MetricSource"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> MetricsSource:
    import capo_compute_optimizer.types.metric_source

    out: MetricsSource = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_compute_optimizer.types.metric_source._deserialize_aws_json_1_0(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> MetricsSource:
    import capo_compute_optimizer.types.metric_source

    out: MetricsSource = []
    for item in data:
        if item is None:
            continue
        out.append(capo_compute_optimizer.types.metric_source._deserialize_cbor(item))
    return out
