"""Generated from Smithy shape ``com.amazonaws.ec2#DomainType``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

DomainType: TypeAlias = Literal[
    "vpc",
    "standard",
]


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: DomainType) -> str:
    return value


def _from_ec2_query_text(text: str) -> DomainType:
    return cast(DomainType, text)


def _serialize_ec2_query(
    value: DomainType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))


def _deserialize_ec2_query(el: Element) -> DomainType:
    return _from_ec2_query_text(el.text or "")
