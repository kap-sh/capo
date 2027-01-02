"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#PlatformDifference``."""

from typing import Literal, TypeAlias, cast

PlatformDifference: TypeAlias = Literal[
    "Hypervisor",
    "NetworkInterface",
    "StorageInterface",
    "InstanceStoreAvailability",
    "VirtualizationType",
    "Architecture",
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: str) -> PlatformDifference:
    return cast(PlatformDifference, data)


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: str) -> PlatformDifference:
    return cast(PlatformDifference, data)
