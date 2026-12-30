"""Generated from Smithy shape ``com.amazonaws.ec2#PaymentOption``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

PaymentOption: TypeAlias = Literal[
    "AllUpfront",
    "PartialUpfront",
    "NoUpfront",
]


# --- ec2Query ser/de ---
def from_ec2_query_text(text: str) -> PaymentOption:
    return cast(PaymentOption, text)


def deserialize_ec2_query(el: Element) -> PaymentOption:
    return from_ec2_query_text(el.text or "")
