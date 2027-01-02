"""Generated from Smithy shape ``com.amazonaws.shield#SubResourceType``."""

from typing import Literal, TypeAlias, cast

SubResourceType: TypeAlias = Literal[
    "IP",
    "URL",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: str) -> SubResourceType:
    return cast(SubResourceType, data)


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: str) -> SubResourceType:
    return cast(SubResourceType, data)
