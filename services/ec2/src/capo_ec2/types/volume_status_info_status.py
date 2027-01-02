"""Generated from Smithy shape ``com.amazonaws.ec2#VolumeStatusInfoStatus``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

VolumeStatusInfoStatus: TypeAlias = Literal[
    "ok",
    "impaired",
    "insufficient-data",
    "warning",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> VolumeStatusInfoStatus:
    return cast(VolumeStatusInfoStatus, text)


def _deserialize_ec2_query(el: Element) -> VolumeStatusInfoStatus:
    return _from_ec2_query_text(el.text or "")
