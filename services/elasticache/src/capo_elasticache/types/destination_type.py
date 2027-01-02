"""Generated from Smithy shape ``com.amazonaws.elasticache#DestinationType``."""

from typing import Literal, TypeAlias, cast

from capo_elasticache._protocol.xml import Element

DestinationType: TypeAlias = Literal[
    "cloudwatch-logs",
    "kinesis-firehose",
]


# --- awsQuery ser/de ---
def _to_query_text(value: DestinationType) -> str:
    return value


def _from_query_text(text: str) -> DestinationType:
    return cast(DestinationType, text)


def _serialize_query(
    value: DestinationType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> DestinationType:
    return _from_query_text(el.text or "")
