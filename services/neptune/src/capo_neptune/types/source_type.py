"""Generated from Smithy shape ``com.amazonaws.neptune#SourceType``."""

from typing import Literal, TypeAlias, cast

from capo_neptune._protocol.xml import Element

SourceType: TypeAlias = Literal[
    "db-instance",
    "db-parameter-group",
    "db-security-group",
    "db-snapshot",
    "db-cluster",
    "db-cluster-snapshot",
]


# --- awsQuery ser/de ---
def _to_query_text(value: SourceType) -> str:
    return value


def _from_query_text(text: str) -> SourceType:
    return cast(SourceType, text)


def _serialize_query(
    value: SourceType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> SourceType:
    return _from_query_text(el.text or "")
