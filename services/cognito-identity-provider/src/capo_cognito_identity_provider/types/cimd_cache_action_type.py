"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#CIMDCacheActionType``."""

from typing import Literal, TypeAlias, cast

CIMDCacheActionType: TypeAlias = Literal[
    "REFRESH",
    "INVALIDATE",
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: CIMDCacheActionType) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> CIMDCacheActionType:
    return cast(CIMDCacheActionType, data)
