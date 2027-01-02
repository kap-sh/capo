"""Generated from Smithy shape ``com.amazonaws.elasticache#LogFormat``."""

from typing import Literal, TypeAlias, cast

from capo_elasticache._protocol.xml import Element

LogFormat: TypeAlias = Literal[
    "text",
    "json",
]


# --- awsQuery ser/de ---
def _to_query_text(value: LogFormat) -> str:
    return value


def _from_query_text(text: str) -> LogFormat:
    return cast(LogFormat, text)


def _serialize_query(
    value: LogFormat, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> LogFormat:
    return _from_query_text(el.text or "")
