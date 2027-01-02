"""Generated from Smithy shape ``com.amazonaws.cloudformation#AccountFilterType``."""

from typing import Literal, TypeAlias, cast

from capo_cloudformation._protocol.xml import Element

AccountFilterType: TypeAlias = Literal[
    "NONE",
    "INTERSECTION",
    "DIFFERENCE",
    "UNION",
]


# --- awsQuery ser/de ---
def _to_query_text(value: AccountFilterType) -> str:
    return value


def _from_query_text(text: str) -> AccountFilterType:
    return cast(AccountFilterType, text)


def _serialize_query(
    value: AccountFilterType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> AccountFilterType:
    return _from_query_text(el.text or "")
