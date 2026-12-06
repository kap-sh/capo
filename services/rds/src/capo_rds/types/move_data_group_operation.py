"""Generated from Smithy shape ``com.amazonaws.rds#MoveDataGroupOperation``."""

from typing import Literal, TypeAlias, cast

from capo_rds._protocol.xml import Element

MoveDataGroupOperation: TypeAlias = Literal[
    "prepare-move",
    "execute-move",
    "cancel-move",
]


# --- awsQuery ser/de ---
def to_query_text(value: MoveDataGroupOperation) -> str:
    return value


def from_query_text(text: str) -> MoveDataGroupOperation:
    return cast(MoveDataGroupOperation, text)


def serialize_query(
    value: MoveDataGroupOperation, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, to_query_text(value)))


def deserialize_query(el: Element) -> MoveDataGroupOperation:
    return from_query_text(el.text or "")
