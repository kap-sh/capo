"""Generated from Smithy shape ``com.amazonaws.ec2#SecurityGroupAttributeName``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

SecurityGroupAttributeName: TypeAlias = Literal["maxRules",]


# --- ec2Query ser/de ---
def to_ec2_query_text(value: SecurityGroupAttributeName) -> str:
    return value


def from_ec2_query_text(text: str) -> SecurityGroupAttributeName:
    return cast(SecurityGroupAttributeName, text)


def serialize_ec2_query(
    value: SecurityGroupAttributeName, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, to_ec2_query_text(value)))


def deserialize_ec2_query(el: Element) -> SecurityGroupAttributeName:
    return from_ec2_query_text(el.text or "")
