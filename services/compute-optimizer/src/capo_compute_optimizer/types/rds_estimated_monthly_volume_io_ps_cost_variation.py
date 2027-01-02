"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#RDSEstimatedMonthlyVolumeIOPsCostVariation``."""

from typing import Literal, TypeAlias, cast

RDSEstimatedMonthlyVolumeIOPsCostVariation: TypeAlias = Literal[
    "None",
    "Low",
    "Medium",
    "High",
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: str) -> RDSEstimatedMonthlyVolumeIOPsCostVariation:
    return cast(RDSEstimatedMonthlyVolumeIOPsCostVariation, data)


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: str) -> RDSEstimatedMonthlyVolumeIOPsCostVariation:
    return cast(RDSEstimatedMonthlyVolumeIOPsCostVariation, data)
