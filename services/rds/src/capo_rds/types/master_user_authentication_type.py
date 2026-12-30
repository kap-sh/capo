"""Generated from Smithy shape ``com.amazonaws.rds#MasterUserAuthenticationType``."""

from typing import Literal, TypeAlias

MasterUserAuthenticationType: TypeAlias = Literal[
    "password",
    "iam-db-auth",
]


# --- awsQuery ser/de ---
def to_query_text(value: MasterUserAuthenticationType) -> str:
    return value


def serialize_query(
    value: MasterUserAuthenticationType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, to_query_text(value)))
