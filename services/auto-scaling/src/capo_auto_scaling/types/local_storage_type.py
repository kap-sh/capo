"""Generated from Smithy shape ``com.amazonaws.autoscaling#LocalStorageType``."""

from typing import Literal, TypeAlias, cast

from capo_auto_scaling._protocol.xml import Element

LocalStorageType: TypeAlias = Literal[
    "hdd",
    "ssd",
]


# --- awsQuery ser/de ---
def _to_query_text(value: LocalStorageType) -> str:
    return value


def _from_query_text(text: str) -> LocalStorageType:
    return cast(LocalStorageType, text)


def _serialize_query(
    value: LocalStorageType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> LocalStorageType:
    return _from_query_text(el.text or "")
