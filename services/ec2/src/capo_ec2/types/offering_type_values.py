"""Generated from Smithy shape ``com.amazonaws.ec2#OfferingTypeValues``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

OfferingTypeValues: TypeAlias = Literal[
    "Heavy Utilization",
    "Medium Utilization",
    "Light Utilization",
    "No Upfront",
    "Partial Upfront",
    "All Upfront",
]


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: OfferingTypeValues) -> str:
    return value


def _from_ec2_query_text(text: str) -> OfferingTypeValues:
    return cast(OfferingTypeValues, text)


def _serialize_ec2_query(
    value: OfferingTypeValues, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))


def _deserialize_ec2_query(el: Element) -> OfferingTypeValues:
    return _from_ec2_query_text(el.text or "")
