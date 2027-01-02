"""Generated from Smithy shape ``com.amazonaws.ses#DimensionValueSource``."""

from typing import Literal, TypeAlias, cast

from capo_ses._protocol.xml import Element

DimensionValueSource: TypeAlias = Literal[
    "messageTag",
    "emailHeader",
    "linkTag",
]


# --- awsQuery ser/de ---
def _to_query_text(value: DimensionValueSource) -> str:
    return value


def _from_query_text(text: str) -> DimensionValueSource:
    return cast(DimensionValueSource, text)


def _serialize_query(
    value: DimensionValueSource, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> DimensionValueSource:
    return _from_query_text(el.text or "")
