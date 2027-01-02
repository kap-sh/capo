"""Generated from Smithy shape ``com.amazonaws.lightsail#BucketCorsAllowedMethods``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lightsail.types.bucket_cors_allowed_method

BucketCorsAllowedMethods: TypeAlias = list[
    "capo_lightsail.types.bucket_cors_allowed_method.BucketCorsAllowedMethod"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: BucketCorsAllowedMethods) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> BucketCorsAllowedMethods:
    return [item for item in data if item is not None]
