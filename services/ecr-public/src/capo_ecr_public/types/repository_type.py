"""Generated from Smithy shape ``com.amazonaws.ecrpublic#RepositoryType``."""

from typing import Literal, TypeAlias, cast

RepositoryType: TypeAlias = Literal[
    "FREE",
    "PREMIUM",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: RepositoryType) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> RepositoryType:
    return cast(RepositoryType, data)
