"""Generated from Smithy shape ``com.amazonaws.rds#MasterUserAuthenticationType``."""

from typing import Literal, TypeAlias

MasterUserAuthenticationType: TypeAlias = Literal[
    "password",
    "iam-db-auth",
]


# --- awsQuery ser/de ---
def _to_query_text(value: MasterUserAuthenticationType) -> str:
    return value


def _serialize_query(
    value: MasterUserAuthenticationType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))
