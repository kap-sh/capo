"""Generated from Smithy shape ``com.amazonaws.transfer#ProfileType``."""

from typing import Literal, TypeAlias, cast

ProfileType: TypeAlias = Literal[
    "LOCAL",
    "PARTNER",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ProfileType) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> ProfileType:
    return cast(ProfileType, data)
