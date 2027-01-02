"""Generated from Smithy shape ``com.amazonaws.ec2#LogDestinationType``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

LogDestinationType: TypeAlias = Literal[
    "cloud-watch-logs",
    "s3",
    "kinesis-data-firehose",
]


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: LogDestinationType) -> str:
    return value


def _from_ec2_query_text(text: str) -> LogDestinationType:
    return cast(LogDestinationType, text)


def _serialize_ec2_query(
    value: LogDestinationType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))


def _deserialize_ec2_query(el: Element) -> LogDestinationType:
    return _from_ec2_query_text(el.text or "")
