"""Generated from Smithy shape ``com.amazonaws.networkfirewall#Settings``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_network_firewall.types.setting

Settings: TypeAlias = list["capo_network_firewall.types.setting.Setting"]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: Settings) -> list:
    return list(value)


def _deserialize_aws_json_1_0(data: list) -> Settings:
    return [item for item in data if item is not None]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: Settings) -> list:
    return list(value)


def _deserialize_cbor(data: list) -> Settings:
    return [item for item in data if item is not None]
