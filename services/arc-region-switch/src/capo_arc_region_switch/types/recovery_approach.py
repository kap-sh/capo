"""Generated from Smithy shape ``com.amazonaws.arcregionswitch#RecoveryApproach``."""

from typing import Literal, TypeAlias, cast

RecoveryApproach: TypeAlias = Literal[
    "activeActive",
    "activePassive",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: RecoveryApproach) -> str:
    return value


def _deserialize_aws_json_1_0(data: str) -> RecoveryApproach:
    return cast(RecoveryApproach, data)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: RecoveryApproach) -> str:
    return value


def _deserialize_cbor(data: str) -> RecoveryApproach:
    return cast(RecoveryApproach, data)
