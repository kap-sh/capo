"""Generated from Smithy shape ``com.amazonaws.workspaces#ModelErrorCode``."""

from typing import Literal, TypeAlias, cast

ModelErrorCode: TypeAlias = Literal["NOT_FOUND",]


# --- awsJson1_1 ser/de ---
def deserialize_aws_json_1_1(data: str) -> ModelErrorCode:
    return cast(ModelErrorCode, data)


# --- rpcv2Cbor ser/de ---
def deserialize_cbor(data: str) -> ModelErrorCode:
    return cast(ModelErrorCode, data)
