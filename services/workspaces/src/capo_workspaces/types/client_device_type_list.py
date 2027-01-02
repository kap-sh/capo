"""Generated from Smithy shape ``com.amazonaws.workspaces#ClientDeviceTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces.types.client_device_type

ClientDeviceTypeList: TypeAlias = list[
    "capo_workspaces.types.client_device_type.ClientDeviceType"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ClientDeviceTypeList) -> list:
    import capo_workspaces.types.client_device_type

    out: list = []
    for item in value:
        out.append(
            capo_workspaces.types.client_device_type._serialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ClientDeviceTypeList) -> list:
    import capo_workspaces.types.client_device_type

    out: list = []
    for item in value:
        out.append(capo_workspaces.types.client_device_type._serialize_cbor(item))
    return out
