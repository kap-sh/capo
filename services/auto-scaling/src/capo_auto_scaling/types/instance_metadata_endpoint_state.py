"""Generated from Smithy shape ``com.amazonaws.autoscaling#InstanceMetadataEndpointState``."""

from typing import Literal, TypeAlias, cast

from capo_auto_scaling._protocol.xml import Element

InstanceMetadataEndpointState: TypeAlias = Literal[
    "disabled",
    "enabled",
]


# --- awsQuery ser/de ---
def _to_query_text(value: InstanceMetadataEndpointState) -> str:
    return value


def _from_query_text(text: str) -> InstanceMetadataEndpointState:
    return cast(InstanceMetadataEndpointState, text)


def _serialize_query(
    value: InstanceMetadataEndpointState, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> InstanceMetadataEndpointState:
    return _from_query_text(el.text or "")
