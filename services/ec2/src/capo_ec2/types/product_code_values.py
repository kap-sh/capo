"""Generated from Smithy shape ``com.amazonaws.ec2#ProductCodeValues``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

ProductCodeValues: TypeAlias = Literal[
    "devpay",
    "marketplace",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> ProductCodeValues:
    return cast(ProductCodeValues, text)


def _deserialize_ec2_query(el: Element) -> ProductCodeValues:
    return _from_ec2_query_text(el.text or "")
