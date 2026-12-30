"""Generated from Smithy shape ``com.amazonaws.iam#ContextKeyTypeEnum``."""

from typing import Literal, TypeAlias

ContextKeyTypeEnum: TypeAlias = Literal[
    "string",
    "stringList",
    "numeric",
    "numericList",
    "boolean",
    "booleanList",
    "ip",
    "ipList",
    "binary",
    "binaryList",
    "date",
    "dateList",
]


# --- awsQuery ser/de ---
def to_query_text(value: ContextKeyTypeEnum) -> str:
    return value


def serialize_query(
    value: ContextKeyTypeEnum, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, to_query_text(value)))
