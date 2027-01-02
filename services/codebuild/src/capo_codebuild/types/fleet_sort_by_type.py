"""Generated from Smithy shape ``com.amazonaws.codebuild#FleetSortByType``."""

from typing import Literal, TypeAlias

FleetSortByType: TypeAlias = Literal[
    "NAME",
    "CREATED_TIME",
    "LAST_MODIFIED_TIME",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: FleetSortByType) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: FleetSortByType) -> str:
    return value
