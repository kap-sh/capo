"""Generated from Smithy shape ``com.amazonaws.memorydb#ServiceUpdateType``."""

from typing import Literal, TypeAlias, cast

ServiceUpdateType: TypeAlias = Literal["security-update",]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: str) -> ServiceUpdateType:
    return cast(ServiceUpdateType, data)


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: str) -> ServiceUpdateType:
    return cast(ServiceUpdateType, data)
