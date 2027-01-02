"""Generated from Smithy shape ``com.amazonaws.ec2#Igmpv2SupportValue``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

Igmpv2SupportValue: TypeAlias = Literal[
    "enable",
    "disable",
]


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: Igmpv2SupportValue) -> str:
    return value


def _from_ec2_query_text(text: str) -> Igmpv2SupportValue:
    return cast(Igmpv2SupportValue, text)


def _serialize_ec2_query(
    value: Igmpv2SupportValue, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))


def _deserialize_ec2_query(el: Element) -> Igmpv2SupportValue:
    return _from_ec2_query_text(el.text or "")
