"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#FeatureType``."""

from typing import Literal, TypeAlias, cast

FeatureType: TypeAlias = Literal[
    "ENABLED",
    "DISABLED",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: FeatureType) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> FeatureType:
    return cast(FeatureType, data)
