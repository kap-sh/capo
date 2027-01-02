"""Generated from Smithy shape ``com.amazonaws.ec2#DestinationFileFormat``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

DestinationFileFormat: TypeAlias = Literal[
    "plain-text",
    "parquet",
]


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: DestinationFileFormat) -> str:
    return value


def _from_ec2_query_text(text: str) -> DestinationFileFormat:
    return cast(DestinationFileFormat, text)


def _serialize_ec2_query(
    value: DestinationFileFormat, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))


def _deserialize_ec2_query(el: Element) -> DestinationFileFormat:
    return _from_ec2_query_text(el.text or "")
