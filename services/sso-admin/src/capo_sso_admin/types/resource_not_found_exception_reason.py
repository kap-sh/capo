"""Generated from Smithy shape ``com.amazonaws.ssoadmin#ResourceNotFoundExceptionReason``."""

from typing import Literal, TypeAlias, cast

ResourceNotFoundExceptionReason: TypeAlias = Literal["KMS_NotFoundException",]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: str) -> ResourceNotFoundExceptionReason:
    return cast(ResourceNotFoundExceptionReason, data)
