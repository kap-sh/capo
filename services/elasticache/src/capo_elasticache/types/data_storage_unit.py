"""Generated from Smithy shape ``com.amazonaws.elasticache#DataStorageUnit``."""

from typing import Literal, TypeAlias, cast

from capo_elasticache._protocol.xml import Element

DataStorageUnit: TypeAlias = Literal["GB",]


# --- awsQuery ser/de ---
def _to_query_text(value: DataStorageUnit) -> str:
    return value


def _from_query_text(text: str) -> DataStorageUnit:
    return cast(DataStorageUnit, text)


def _serialize_query(
    value: DataStorageUnit, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> DataStorageUnit:
    return _from_query_text(el.text or "")
