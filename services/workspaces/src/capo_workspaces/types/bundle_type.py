"""Generated from Smithy shape ``com.amazonaws.workspaces#BundleType``."""

from typing import Literal, TypeAlias, cast

BundleType: TypeAlias = Literal[
    "REGULAR",
    "STANDBY",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: str) -> BundleType:
    return cast(BundleType, data)


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: str) -> BundleType:
    return cast(BundleType, data)
