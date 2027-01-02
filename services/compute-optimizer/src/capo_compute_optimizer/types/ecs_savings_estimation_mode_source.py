"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#ECSSavingsEstimationModeSource``."""

from typing import Literal, TypeAlias, cast

ECSSavingsEstimationModeSource: TypeAlias = Literal[
    "PublicPricing",
    "CostExplorerRightsizing",
    "CostOptimizationHub",
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: str) -> ECSSavingsEstimationModeSource:
    return cast(ECSSavingsEstimationModeSource, data)


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: str) -> ECSSavingsEstimationModeSource:
    return cast(ECSSavingsEstimationModeSource, data)
