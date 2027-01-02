"""Generated from Smithy shape ``com.amazonaws.iotfleetwise#EncryptionType``."""

from typing import Literal, TypeAlias, cast

EncryptionType: TypeAlias = Literal[
    "KMS_BASED_ENCRYPTION",
    "FLEETWISE_DEFAULT_ENCRYPTION",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: EncryptionType) -> str:
    return value


def _deserialize_aws_json_1_0(data: str) -> EncryptionType:
    return cast(EncryptionType, data)
