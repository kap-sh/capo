"""Generated from Smithy shape ``com.amazonaws.cloudformation#ConcurrencyMode``."""

from typing import Literal, TypeAlias, cast

from capo_cloudformation._protocol.xml import Element

ConcurrencyMode: TypeAlias = Literal[
    "STRICT_FAILURE_TOLERANCE",
    "SOFT_FAILURE_TOLERANCE",
]


# --- awsQuery ser/de ---
def _to_query_text(value: ConcurrencyMode) -> str:
    return value


def _from_query_text(text: str) -> ConcurrencyMode:
    return cast(ConcurrencyMode, text)


def _serialize_query(
    value: ConcurrencyMode, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> ConcurrencyMode:
    return _from_query_text(el.text or "")
