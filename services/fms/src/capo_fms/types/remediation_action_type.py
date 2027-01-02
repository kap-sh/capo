"""Generated from Smithy shape ``com.amazonaws.fms#RemediationActionType``."""

from typing import Literal, TypeAlias, cast

RemediationActionType: TypeAlias = Literal[
    "REMOVE",
    "MODIFY",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: str) -> RemediationActionType:
    return cast(RemediationActionType, data)


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: str) -> RemediationActionType:
    return cast(RemediationActionType, data)
