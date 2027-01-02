"""Generated from Smithy shape ``com.amazonaws.lightsail#ResourceBucketAccess``."""

from typing import Literal, TypeAlias

ResourceBucketAccess: TypeAlias = Literal[
    "allow",
    "deny",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ResourceBucketAccess) -> str:
    return value
