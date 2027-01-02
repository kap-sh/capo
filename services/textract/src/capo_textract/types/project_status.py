"""Generated from Smithy shape ``com.amazonaws.textract#ProjectStatus``."""

from typing import Literal, TypeAlias, cast

ProjectStatus: TypeAlias = Literal[
    "COMPLETED",
    "FAILED",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: str) -> ProjectStatus:
    return cast(ProjectStatus, data)


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: str) -> ProjectStatus:
    return cast(ProjectStatus, data)
