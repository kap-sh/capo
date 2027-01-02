"""Generated from Smithy shape ``com.amazonaws.rds#ExportSourceType``."""

from typing import Literal, TypeAlias, cast

from capo_rds._protocol.xml import Element

ExportSourceType: TypeAlias = Literal[
    "SNAPSHOT",
    "CLUSTER",
]


# --- awsQuery ser/de ---
def _to_query_text(value: ExportSourceType) -> str:
    return value


def _from_query_text(text: str) -> ExportSourceType:
    return cast(ExportSourceType, text)


def _serialize_query(
    value: ExportSourceType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> ExportSourceType:
    return _from_query_text(el.text or "")
