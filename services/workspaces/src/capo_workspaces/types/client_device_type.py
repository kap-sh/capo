"""Generated from Smithy shape ``com.amazonaws.workspaces#ClientDeviceType``."""

from typing import Literal, TypeAlias

ClientDeviceType: TypeAlias = Literal[
    "DeviceTypeWindows",
    "DeviceTypeOsx",
    "DeviceTypeAndroid",
    "DeviceTypeIos",
    "DeviceTypeLinux",
    "DeviceTypeWeb",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ClientDeviceType) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ClientDeviceType) -> str:
    return value
