"""Generated from Smithy shape ``com.amazonaws.snowball#TargetOnDeviceServiceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_snowball.types.target_on_device_service

TargetOnDeviceServiceList: TypeAlias = list[
    "capo_snowball.types.target_on_device_service.TargetOnDeviceService"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TargetOnDeviceServiceList) -> list:
    import capo_snowball.types.target_on_device_service

    out: list = []
    for item in value:
        out.append(
            capo_snowball.types.target_on_device_service._serialize_aws_json_1_1(item)
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> TargetOnDeviceServiceList:
    import capo_snowball.types.target_on_device_service

    out: TargetOnDeviceServiceList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_snowball.types.target_on_device_service._deserialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: TargetOnDeviceServiceList) -> list:
    import capo_snowball.types.target_on_device_service

    out: list = []
    for item in value:
        out.append(capo_snowball.types.target_on_device_service._serialize_cbor(item))
    return out


def _deserialize_cbor(data: list) -> TargetOnDeviceServiceList:
    import capo_snowball.types.target_on_device_service

    out: TargetOnDeviceServiceList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_snowball.types.target_on_device_service._deserialize_cbor(item))
    return out
