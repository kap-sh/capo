"""Generated from Smithy shape ``com.amazonaws.ec2#BandwidthWeightingType``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

BandwidthWeightingType: TypeAlias = Literal[
    "default",
    "vpc-1",
    "ebs-1",
]


# --- ec2Query ser/de ---
def from_ec2_query_text(text: str) -> BandwidthWeightingType:
    return cast(BandwidthWeightingType, text)


def deserialize_ec2_query(el: Element) -> BandwidthWeightingType:
    return from_ec2_query_text(el.text or "")
