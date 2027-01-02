"""Generated from Smithy shape ``com.amazonaws.pi#DimensionMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pi.types.request_string

DimensionMap: TypeAlias = dict[
    "capo_pi.types.request_string.RequestString",
    "capo_pi.types.request_string.RequestString",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DimensionMap:
    out: DimensionMap = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> DimensionMap:
    out: DimensionMap = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
