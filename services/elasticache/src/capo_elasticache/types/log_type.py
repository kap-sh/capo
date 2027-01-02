"""Generated from Smithy shape ``com.amazonaws.elasticache#LogType``."""

from typing import Literal, TypeAlias, cast

from capo_elasticache._protocol.xml import Element

LogType: TypeAlias = Literal[
    "slow-log",
    "engine-log",
]


# --- awsQuery ser/de ---
def _to_query_text(value: LogType) -> str:
    return value


def _from_query_text(text: str) -> LogType:
    return cast(LogType, text)


def _serialize_query(value: LogType, pairs: list[tuple[str, str]], prefix: str) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> LogType:
    return _from_query_text(el.text or "")
