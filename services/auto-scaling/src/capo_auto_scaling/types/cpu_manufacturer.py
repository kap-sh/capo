"""Generated from Smithy shape ``com.amazonaws.autoscaling#CpuManufacturer``."""

from typing import Literal, TypeAlias, cast

from capo_auto_scaling._protocol.xml import Element

CpuManufacturer: TypeAlias = Literal[
    "intel",
    "amd",
    "amazon-web-services",
    "apple",
]


# --- awsQuery ser/de ---
def _to_query_text(value: CpuManufacturer) -> str:
    return value


def _from_query_text(text: str) -> CpuManufacturer:
    return cast(CpuManufacturer, text)


def _serialize_query(
    value: CpuManufacturer, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> CpuManufacturer:
    return _from_query_text(el.text or "")
