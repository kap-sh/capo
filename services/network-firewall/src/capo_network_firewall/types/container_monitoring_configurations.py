"""Generated from Smithy shape ``com.amazonaws.networkfirewall#ContainerMonitoringConfigurations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_network_firewall.types.container_monitoring_configuration

ContainerMonitoringConfigurations: TypeAlias = list[
    "capo_network_firewall.types.container_monitoring_configuration.ContainerMonitoringConfiguration"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ContainerMonitoringConfigurations) -> list:
    import capo_network_firewall.types.container_monitoring_configuration

    out: list = []
    for item in value:
        out.append(
            capo_network_firewall.types.container_monitoring_configuration._serialize_aws_json_1_0(
                item
            )
        )
    return out


def _deserialize_aws_json_1_0(data: list) -> ContainerMonitoringConfigurations:
    import capo_network_firewall.types.container_monitoring_configuration

    out: ContainerMonitoringConfigurations = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_network_firewall.types.container_monitoring_configuration._deserialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ContainerMonitoringConfigurations) -> list:
    import capo_network_firewall.types.container_monitoring_configuration

    out: list = []
    for item in value:
        out.append(
            capo_network_firewall.types.container_monitoring_configuration._serialize_cbor(
                item
            )
        )
    return out


def _deserialize_cbor(data: list) -> ContainerMonitoringConfigurations:
    import capo_network_firewall.types.container_monitoring_configuration

    out: ContainerMonitoringConfigurations = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_network_firewall.types.container_monitoring_configuration._deserialize_cbor(
                item
            )
        )
    return out
