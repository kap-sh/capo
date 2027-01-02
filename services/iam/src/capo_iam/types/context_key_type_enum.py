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
def _to_query_text(value: ContextKeyTypeEnum) -> str:
    return value


def _serialize_query(
    value: ContextKeyTypeEnum, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))
