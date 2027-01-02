"""Generated from Smithy shape ``com.amazonaws.autoscaling#AcceleratorType``."""

from typing import Literal, TypeAlias, cast

from capo_auto_scaling._protocol.xml import Element

AcceleratorType: TypeAlias = Literal[
    "gpu",
    "fpga",
    "inference",
]


# --- awsQuery ser/de ---
def _to_query_text(value: AcceleratorType) -> str:
    return value


def _from_query_text(text: str) -> AcceleratorType:
    return cast(AcceleratorType, text)


def _serialize_query(
    value: AcceleratorType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> AcceleratorType:
    return _from_query_text(el.text or "")
