"""Generated from Smithy shape ``com.amazonaws.glue#PrincipalType``."""

from typing import Literal, TypeAlias, cast

PrincipalType: TypeAlias = Literal[
    "USER",
    "ROLE",
    "GROUP",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: PrincipalType) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> PrincipalType:
    return cast(PrincipalType, data)
