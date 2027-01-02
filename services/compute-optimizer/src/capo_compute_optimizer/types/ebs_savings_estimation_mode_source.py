"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#EBSSavingsEstimationModeSource``."""

from typing import Literal, TypeAlias, cast

EBSSavingsEstimationModeSource: TypeAlias = Literal[
    "PublicPricing",
    "CostExplorerRightsizing",
    "CostOptimizationHub",
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: str) -> EBSSavingsEstimationModeSource:
    return cast(EBSSavingsEstimationModeSource, data)


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: str) -> EBSSavingsEstimationModeSource:
    return cast(EBSSavingsEstimationModeSource, data)
