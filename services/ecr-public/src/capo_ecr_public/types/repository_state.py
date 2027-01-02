"""Generated from Smithy shape ``com.amazonaws.ecrpublic#RepositoryState``."""

from typing import Literal, TypeAlias, cast

RepositoryState: TypeAlias = Literal[
    "DRAFT",
    "AVAILABLE",
    "HIDDEN",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: RepositoryState) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> RepositoryState:
    return cast(RepositoryState, data)
