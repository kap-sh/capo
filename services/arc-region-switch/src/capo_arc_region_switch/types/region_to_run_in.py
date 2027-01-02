"""Generated from Smithy shape ``com.amazonaws.arcregionswitch#RegionToRunIn``."""

from typing import Literal, TypeAlias, cast

RegionToRunIn: TypeAlias = Literal[
    "activatingRegion",
    "deactivatingRegion",
    "activeRegion",
    "inactiveRegion",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: RegionToRunIn) -> str:
    return value


def _deserialize_aws_json_1_0(data: str) -> RegionToRunIn:
    return cast(RegionToRunIn, data)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: RegionToRunIn) -> str:
    return value


def _deserialize_cbor(data: str) -> RegionToRunIn:
    return cast(RegionToRunIn, data)
