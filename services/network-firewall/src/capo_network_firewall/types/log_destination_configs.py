"""Generated from Smithy shape ``com.amazonaws.networkfirewall#LogDestinationConfigs``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_network_firewall.types.log_destination_config

LogDestinationConfigs: TypeAlias = list[
    "capo_network_firewall.types.log_destination_config.LogDestinationConfig"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: LogDestinationConfigs) -> list:
    import capo_network_firewall.types.log_destination_config

    out: list = []
    for item in value:
        out.append(
            capo_network_firewall.types.log_destination_config._serialize_aws_json_1_0(
                item
            )
        )
    return out


def _deserialize_aws_json_1_0(data: list) -> LogDestinationConfigs:
    import capo_network_firewall.types.log_destination_config

    out: LogDestinationConfigs = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_network_firewall.types.log_destination_config._deserialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: LogDestinationConfigs) -> list:
    import capo_network_firewall.types.log_destination_config

    out: list = []
    for item in value:
        out.append(
            capo_network_firewall.types.log_destination_config._serialize_cbor(item)
        )
    return out


def _deserialize_cbor(data: list) -> LogDestinationConfigs:
    import capo_network_firewall.types.log_destination_config

    out: LogDestinationConfigs = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_network_firewall.types.log_destination_config._deserialize_cbor(item)
        )
    return out
