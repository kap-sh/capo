"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#SavingsEstimationMode``."""

from typing import Literal, TypeAlias, cast

SavingsEstimationMode: TypeAlias = Literal[
    "AfterDiscounts",
    "BeforeDiscounts",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: SavingsEstimationMode) -> str:
    return value


def _deserialize_aws_json_1_0(data: str) -> SavingsEstimationMode:
    return cast(SavingsEstimationMode, data)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: SavingsEstimationMode) -> str:
    return value


def _deserialize_cbor(data: str) -> SavingsEstimationMode:
    return cast(SavingsEstimationMode, data)
