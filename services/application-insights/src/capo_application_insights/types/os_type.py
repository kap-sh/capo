"""Generated from Smithy shape ``com.amazonaws.applicationinsights#OsType``."""

from typing import Literal, TypeAlias, cast

OsType: TypeAlias = Literal[
    "WINDOWS",
    "LINUX",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: str) -> OsType:
    return cast(OsType, data)


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: str) -> OsType:
    return cast(OsType, data)
