"""Generated from Smithy shape ``com.amazonaws.ec2#SpreadLevel``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

SpreadLevel: TypeAlias = Literal[
    "host",
    "rack",
]


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: SpreadLevel) -> str:
    return value


def _from_ec2_query_text(text: str) -> SpreadLevel:
    return cast(SpreadLevel, text)


def _serialize_ec2_query(
    value: SpreadLevel, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))


def _deserialize_ec2_query(el: Element) -> SpreadLevel:
    return _from_ec2_query_text(el.text or "")
