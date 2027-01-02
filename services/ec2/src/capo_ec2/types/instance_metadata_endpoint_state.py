"""Generated from Smithy shape ``com.amazonaws.ec2#InstanceMetadataEndpointState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

InstanceMetadataEndpointState: TypeAlias = Literal[
    "disabled",
    "enabled",
]


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: InstanceMetadataEndpointState) -> str:
    return value


def _from_ec2_query_text(text: str) -> InstanceMetadataEndpointState:
    return cast(InstanceMetadataEndpointState, text)


def _serialize_ec2_query(
    value: InstanceMetadataEndpointState, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))


def _deserialize_ec2_query(el: Element) -> InstanceMetadataEndpointState:
    return _from_ec2_query_text(el.text or "")
