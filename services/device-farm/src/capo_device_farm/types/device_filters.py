"""Generated from Smithy shape ``com.amazonaws.devicefarm#DeviceFilters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_device_farm.types.device_filter

DeviceFilters: TypeAlias = list["capo_device_farm.types.device_filter.DeviceFilter"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeviceFilters) -> list:
    import capo_device_farm.types.device_filter

    out: list = []
    for item in value:
        out.append(capo_device_farm.types.device_filter._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> DeviceFilters:
    import capo_device_farm.types.device_filter

    out: DeviceFilters = []
    for item in data:
        if item is None:
            continue
        out.append(capo_device_farm.types.device_filter._deserialize_aws_json_1_1(item))
    return out
