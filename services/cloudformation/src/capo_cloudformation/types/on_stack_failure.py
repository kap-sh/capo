"""Generated from Smithy shape ``com.amazonaws.cloudformation#OnStackFailure``."""

from typing import Literal, TypeAlias, cast

from capo_cloudformation._protocol.xml import Element

OnStackFailure: TypeAlias = Literal[
    "DO_NOTHING",
    "ROLLBACK",
    "DELETE",
]


# --- awsQuery ser/de ---
def _to_query_text(value: OnStackFailure) -> str:
    return value


def _from_query_text(text: str) -> OnStackFailure:
    return cast(OnStackFailure, text)


def _serialize_query(
    value: OnStackFailure, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> OnStackFailure:
    return _from_query_text(el.text or "")
