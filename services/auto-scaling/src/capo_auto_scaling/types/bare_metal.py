"""Generated from Smithy shape ``com.amazonaws.autoscaling#BareMetal``."""

from typing import Literal, TypeAlias, cast

from capo_auto_scaling._protocol.xml import Element

BareMetal: TypeAlias = Literal[
    "included",
    "excluded",
    "required",
]


# --- awsQuery ser/de ---
def _to_query_text(value: BareMetal) -> str:
    return value


def _from_query_text(text: str) -> BareMetal:
    return cast(BareMetal, text)


def _serialize_query(
    value: BareMetal, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> BareMetal:
    return _from_query_text(el.text or "")
