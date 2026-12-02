"""Generated from Smithy shape ``com.amazonaws.appconfigcloudextension#AccessDeniedReason``."""

from typing import Literal, TypeAlias, cast

"""The reasons access is denied."""
AccessDeniedReason: TypeAlias = Literal[
    "MISSING_AUTHENTICATION",
    "SIGNATURE_EXPIRED",
    "UNKNOWN_ACCESS_KEY",
    "IAM_CREDENTIAL_USED",
    "SIGNATURE_MISMATCH",
    "ACCESS_DENIED_BY_REMOTE",
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: AccessDeniedReason) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> AccessDeniedReason:
    return cast(AccessDeniedReason, data)
