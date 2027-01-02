"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#CIMDCacheActionType``."""

from typing import Literal, TypeAlias

CIMDCacheActionType: TypeAlias = Literal[
    "REFRESH",
    "INVALIDATE",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CIMDCacheActionType) -> str:
    return value
