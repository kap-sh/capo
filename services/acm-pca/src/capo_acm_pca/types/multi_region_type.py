"""Generated from Smithy shape ``com.amazonaws.acmpca#MultiRegionType``."""

from typing import Literal, TypeAlias, cast

MultiRegionType: TypeAlias = Literal[
    "PRIMARY",
    "REPLICA",
]


# --- awsJson1_1 ser/de ---
def deserialize_aws_json_1_1(data: str) -> MultiRegionType:
    return cast(MultiRegionType, data)


# --- rpcv2Cbor ser/de ---
def deserialize_cbor(data: str) -> MultiRegionType:
    return cast(MultiRegionType, data)
