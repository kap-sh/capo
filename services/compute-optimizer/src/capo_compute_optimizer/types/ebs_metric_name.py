"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#EBSMetricName``."""

from typing import Literal, TypeAlias, cast

EBSMetricName: TypeAlias = Literal[
    "VolumeReadOpsPerSecond",
    "VolumeWriteOpsPerSecond",
    "VolumeReadBytesPerSecond",
    "VolumeWriteBytesPerSecond",
    "VolumeIOPSExceeded",
    "VolumeThroughputExceeded",
    "VolumeConsumedBytes",
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: str) -> EBSMetricName:
    return cast(EBSMetricName, data)


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: str) -> EBSMetricName:
    return cast(EBSMetricName, data)
