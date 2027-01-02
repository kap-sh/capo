"""Generated from Smithy shape ``com.amazonaws.identitystore#ThrottlingExceptionReason``."""

from typing import Literal, TypeAlias, cast

ThrottlingExceptionReason: TypeAlias = Literal["KMS_THROTTLING",]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: str) -> ThrottlingExceptionReason:
    return cast(ThrottlingExceptionReason, data)
