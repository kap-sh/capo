"""Generated from Smithy shape ``com.amazonaws.pi#MetricKeyDataPointsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pi.types.metric_key_data_points

MetricKeyDataPointsList: TypeAlias = list[
    "capo_pi.types.metric_key_data_points.MetricKeyDataPoints"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> MetricKeyDataPointsList:
    import capo_pi.types.metric_key_data_points

    out: MetricKeyDataPointsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_pi.types.metric_key_data_points._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> MetricKeyDataPointsList:
    import capo_pi.types.metric_key_data_points

    out: MetricKeyDataPointsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_pi.types.metric_key_data_points._deserialize_cbor(item))
    return out
