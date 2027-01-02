"""Generated from Smithy shape ``com.amazonaws.ec2#OutputFormat``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

OutputFormat: TypeAlias = Literal[
    "csv",
    "parquet",
]


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: OutputFormat) -> str:
    return value


def _from_ec2_query_text(text: str) -> OutputFormat:
    return cast(OutputFormat, text)


def _serialize_ec2_query(
    value: OutputFormat, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))


def _deserialize_ec2_query(el: Element) -> OutputFormat:
    return _from_ec2_query_text(el.text or "")
