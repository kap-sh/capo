"""Generated from Smithy shape ``com.amazonaws.autoscaling#InstanceMetadataHttpTokensState``."""

from typing import Literal, TypeAlias, cast

from capo_auto_scaling._protocol.xml import Element

InstanceMetadataHttpTokensState: TypeAlias = Literal[
    "optional",
    "required",
]


# --- awsQuery ser/de ---
def _to_query_text(value: InstanceMetadataHttpTokensState) -> str:
    return value


def _from_query_text(text: str) -> InstanceMetadataHttpTokensState:
    return cast(InstanceMetadataHttpTokensState, text)


def _serialize_query(
    value: InstanceMetadataHttpTokensState, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> InstanceMetadataHttpTokensState:
    return _from_query_text(el.text or "")
