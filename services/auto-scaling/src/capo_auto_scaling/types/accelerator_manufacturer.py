"""Generated from Smithy shape ``com.amazonaws.autoscaling#AcceleratorManufacturer``."""

from typing import Literal, TypeAlias, cast

from capo_auto_scaling._protocol.xml import Element

AcceleratorManufacturer: TypeAlias = Literal[
    "nvidia",
    "amd",
    "amazon-web-services",
    "xilinx",
]


# --- awsQuery ser/de ---
def _to_query_text(value: AcceleratorManufacturer) -> str:
    return value


def _from_query_text(text: str) -> AcceleratorManufacturer:
    return cast(AcceleratorManufacturer, text)


def _serialize_query(
    value: AcceleratorManufacturer, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> AcceleratorManufacturer:
    return _from_query_text(el.text or "")
