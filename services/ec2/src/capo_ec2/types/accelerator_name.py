"""Generated from Smithy shape ``com.amazonaws.ec2#AcceleratorName``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

AcceleratorName: TypeAlias = Literal[
    "a100",
    "inferentia",
    "k520",
    "k80",
    "m60",
    "radeon-pro-v520",
    "t4",
    "vu9p",
    "v100",
    "a10g",
    "h100",
    "t4g",
    "l40s",
    "l4",
    "gaudi-hl-205",
    "inferentia2",
    "trainium",
    "trainium2",
    "u30",
]


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: AcceleratorName) -> str:
    return value


def _from_ec2_query_text(text: str) -> AcceleratorName:
    return cast(AcceleratorName, text)


def _serialize_ec2_query(
    value: AcceleratorName, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))


def _deserialize_ec2_query(el: Element) -> AcceleratorName:
    return _from_ec2_query_text(el.text or "")
