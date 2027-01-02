"""Generated from Smithy shape ``com.amazonaws.datasync#LocationFilterName``."""

from typing import Literal, TypeAlias

LocationFilterName: TypeAlias = Literal[
    "LocationUri",
    "LocationType",
    "CreationTime",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: LocationFilterName) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: LocationFilterName) -> str:
    return value
