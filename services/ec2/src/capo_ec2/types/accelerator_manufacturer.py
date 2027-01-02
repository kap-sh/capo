"""Generated from Smithy shape ``com.amazonaws.ec2#AcceleratorManufacturer``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

AcceleratorManufacturer: TypeAlias = Literal[
    "amazon-web-services",
    "amd",
    "nvidia",
    "xilinx",
    "habana",
]


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: AcceleratorManufacturer) -> str:
    return value


def _from_ec2_query_text(text: str) -> AcceleratorManufacturer:
    return cast(AcceleratorManufacturer, text)


def _serialize_ec2_query(
    value: AcceleratorManufacturer, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))


def _deserialize_ec2_query(el: Element) -> AcceleratorManufacturer:
    return _from_ec2_query_text(el.text or "")
