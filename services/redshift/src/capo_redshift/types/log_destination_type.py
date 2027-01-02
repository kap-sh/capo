"""Generated from Smithy shape ``com.amazonaws.redshift#LogDestinationType``."""

from typing import Literal, TypeAlias, cast

from capo_redshift._protocol.xml import Element

LogDestinationType: TypeAlias = Literal[
    "s3",
    "cloudwatch",
    "s3table",
]


# --- awsQuery ser/de ---
def _to_query_text(value: LogDestinationType) -> str:
    return value


def _from_query_text(text: str) -> LogDestinationType:
    return cast(LogDestinationType, text)


def _serialize_query(
    value: LogDestinationType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> LogDestinationType:
    return _from_query_text(el.text or "")
