"""Generated from Smithy shape ``com.amazonaws.ec2#VolumeType``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

VolumeType: TypeAlias = Literal[
    "standard",
    "io1",
    "io2",
    "gp2",
    "sc1",
    "st1",
    "gp3",
    "gp3a",
    "io2a",
]


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: VolumeType) -> str:
    return value


def _from_ec2_query_text(text: str) -> VolumeType:
    return cast(VolumeType, text)


def _serialize_ec2_query(
    value: VolumeType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))


def _deserialize_ec2_query(el: Element) -> VolumeType:
    return _from_ec2_query_text(el.text or "")
