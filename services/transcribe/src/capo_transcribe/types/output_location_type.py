"""Generated from Smithy shape ``com.amazonaws.transcribe#OutputLocationType``."""

from typing import Literal, TypeAlias, cast

OutputLocationType: TypeAlias = Literal[
    "CUSTOMER_BUCKET",
    "SERVICE_BUCKET",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: str) -> OutputLocationType:
    return cast(OutputLocationType, data)


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: str) -> OutputLocationType:
    return cast(OutputLocationType, data)
