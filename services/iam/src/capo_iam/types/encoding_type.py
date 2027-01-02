"""Generated from Smithy shape ``com.amazonaws.iam#encodingType``."""

from typing import Literal, TypeAlias

encodingType: TypeAlias = Literal[
    "SSH",
    "PEM",
]


# --- awsQuery ser/de ---
def _to_query_text(value: encodingType) -> str:
    return value


def _serialize_query(
    value: encodingType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))
