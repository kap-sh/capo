"""Generated from Smithy shape ``com.amazonaws.autoscaling#LocalStorage``."""

from typing import Literal, TypeAlias, cast

from capo_auto_scaling._protocol.xml import Element

LocalStorage: TypeAlias = Literal[
    "included",
    "excluded",
    "required",
]


# --- awsQuery ser/de ---
def _to_query_text(value: LocalStorage) -> str:
    return value


def _from_query_text(text: str) -> LocalStorage:
    return cast(LocalStorage, text)


def _serialize_query(
    value: LocalStorage, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> LocalStorage:
    return _from_query_text(el.text or "")
