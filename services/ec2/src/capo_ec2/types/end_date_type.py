"""Generated from Smithy shape ``com.amazonaws.ec2#EndDateType``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

EndDateType: TypeAlias = Literal[
    "unlimited",
    "limited",
]


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: EndDateType) -> str:
    return value


def _from_ec2_query_text(text: str) -> EndDateType:
    return cast(EndDateType, text)


def _serialize_ec2_query(
    value: EndDateType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))


def _deserialize_ec2_query(el: Element) -> EndDateType:
    return _from_ec2_query_text(el.text or "")
