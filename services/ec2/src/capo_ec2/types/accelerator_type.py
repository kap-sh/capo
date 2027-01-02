"""Generated from Smithy shape ``com.amazonaws.ec2#AcceleratorType``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

AcceleratorType: TypeAlias = Literal[
    "gpu",
    "fpga",
    "inference",
    "media",
]


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: AcceleratorType) -> str:
    return value


def _from_ec2_query_text(text: str) -> AcceleratorType:
    return cast(AcceleratorType, text)


def _serialize_ec2_query(
    value: AcceleratorType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))


def _deserialize_ec2_query(el: Element) -> AcceleratorType:
    return _from_ec2_query_text(el.text or "")
