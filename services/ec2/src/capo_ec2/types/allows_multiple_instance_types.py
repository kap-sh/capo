"""Generated from Smithy shape ``com.amazonaws.ec2#AllowsMultipleInstanceTypes``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

AllowsMultipleInstanceTypes: TypeAlias = Literal[
    "on",
    "off",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> AllowsMultipleInstanceTypes:
    return cast(AllowsMultipleInstanceTypes, text)


def _deserialize_ec2_query(el: Element) -> AllowsMultipleInstanceTypes:
    return _from_ec2_query_text(el.text or "")
