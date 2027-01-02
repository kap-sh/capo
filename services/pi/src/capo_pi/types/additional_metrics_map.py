"""Generated from Smithy shape ``com.amazonaws.pi#AdditionalMetricsMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pi.types.double
    import capo_pi.types.request_string

AdditionalMetricsMap: TypeAlias = dict[
    "capo_pi.types.request_string.RequestString", "capo_pi.types.double.Double"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AdditionalMetricsMap:
    out: AdditionalMetricsMap = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = float(value)
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> AdditionalMetricsMap:
    out: AdditionalMetricsMap = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = float(value)
    return out
