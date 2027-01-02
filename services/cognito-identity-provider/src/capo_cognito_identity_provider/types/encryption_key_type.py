"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#EncryptionKeyType``."""

from typing import Literal, TypeAlias, cast

EncryptionKeyType: TypeAlias = Literal[
    "AWS_OWNED_KEY",
    "CUSTOMER_MANAGED_KEY",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: EncryptionKeyType) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> EncryptionKeyType:
    return cast(EncryptionKeyType, data)
