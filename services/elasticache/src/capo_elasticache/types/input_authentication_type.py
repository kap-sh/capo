"""Generated from Smithy shape ``com.amazonaws.elasticache#InputAuthenticationType``."""

from typing import Literal, TypeAlias

InputAuthenticationType: TypeAlias = Literal[
    "password",
    "no-password-required",
    "iam",
]


# --- awsQuery ser/de ---
def to_query_text(value: InputAuthenticationType) -> str:
    return value


def serialize_query(
    value: InputAuthenticationType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, to_query_text(value)))
