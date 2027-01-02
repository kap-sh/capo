"""Generated from Smithy shape ``com.amazonaws.ec2#OfferingClassType``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

OfferingClassType: TypeAlias = Literal[
    "standard",
    "convertible",
]


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: OfferingClassType) -> str:
    return value


def _from_ec2_query_text(text: str) -> OfferingClassType:
    return cast(OfferingClassType, text)


def _serialize_ec2_query(
    value: OfferingClassType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))


def _deserialize_ec2_query(el: Element) -> OfferingClassType:
    return _from_ec2_query_text(el.text or "")
