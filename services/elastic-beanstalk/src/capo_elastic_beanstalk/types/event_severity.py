"""Generated from Smithy shape ``com.amazonaws.elasticbeanstalk#EventSeverity``."""

from typing import Literal, TypeAlias, cast

from capo_elastic_beanstalk._protocol.xml import Element

EventSeverity: TypeAlias = Literal[
    "TRACE",
    "DEBUG",
    "INFO",
    "WARN",
    "ERROR",
    "FATAL",
]


# --- awsQuery ser/de ---
def _to_query_text(value: EventSeverity) -> str:
    return value


def _from_query_text(text: str) -> EventSeverity:
    return cast(EventSeverity, text)


def _serialize_query(
    value: EventSeverity, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> EventSeverity:
    return _from_query_text(el.text or "")
