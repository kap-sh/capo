"""Generated from Smithy shape ``com.amazonaws.autoscaling#InstanceGeneration``."""

from typing import Literal, TypeAlias, cast

from capo_auto_scaling._protocol.xml import Element

InstanceGeneration: TypeAlias = Literal[
    "current",
    "previous",
]


# --- awsQuery ser/de ---
def _to_query_text(value: InstanceGeneration) -> str:
    return value


def _from_query_text(text: str) -> InstanceGeneration:
    return cast(InstanceGeneration, text)


def _serialize_query(
    value: InstanceGeneration, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> InstanceGeneration:
    return _from_query_text(el.text or "")
