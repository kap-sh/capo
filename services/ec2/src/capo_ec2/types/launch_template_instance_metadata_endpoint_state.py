"""Generated from Smithy shape ``com.amazonaws.ec2#LaunchTemplateInstanceMetadataEndpointState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

LaunchTemplateInstanceMetadataEndpointState: TypeAlias = Literal[
    "disabled",
    "enabled",
]


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: LaunchTemplateInstanceMetadataEndpointState) -> str:
    return value


def _from_ec2_query_text(text: str) -> LaunchTemplateInstanceMetadataEndpointState:
    return cast(LaunchTemplateInstanceMetadataEndpointState, text)


def _serialize_ec2_query(
    value: LaunchTemplateInstanceMetadataEndpointState,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))


def _deserialize_ec2_query(el: Element) -> LaunchTemplateInstanceMetadataEndpointState:
    return _from_ec2_query_text(el.text or "")
