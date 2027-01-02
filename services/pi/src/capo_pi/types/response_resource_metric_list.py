"""Generated from Smithy shape ``com.amazonaws.pi#ResponseResourceMetricList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pi.types.response_resource_metric

ResponseResourceMetricList: TypeAlias = list[
    "capo_pi.types.response_resource_metric.ResponseResourceMetric"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ResponseResourceMetricList:
    import capo_pi.types.response_resource_metric

    out: ResponseResourceMetricList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_pi.types.response_resource_metric._deserialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ResponseResourceMetricList:
    import capo_pi.types.response_resource_metric

    out: ResponseResourceMetricList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_pi.types.response_resource_metric._deserialize_cbor(item))
    return out
