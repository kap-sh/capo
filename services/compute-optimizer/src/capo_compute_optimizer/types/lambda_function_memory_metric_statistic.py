"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#LambdaFunctionMemoryMetricStatistic``."""

from typing import Literal, TypeAlias, cast

LambdaFunctionMemoryMetricStatistic: TypeAlias = Literal[
    "LowerBound",
    "UpperBound",
    "Expected",
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: str) -> LambdaFunctionMemoryMetricStatistic:
    return cast(LambdaFunctionMemoryMetricStatistic, data)


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: str) -> LambdaFunctionMemoryMetricStatistic:
    return cast(LambdaFunctionMemoryMetricStatistic, data)
