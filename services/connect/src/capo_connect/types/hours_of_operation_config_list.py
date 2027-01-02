"""Generated from Smithy shape ``com.amazonaws.connect#HoursOfOperationConfigList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.hours_of_operation_config

HoursOfOperationConfigList: TypeAlias = list[
    "capo_connect.types.hours_of_operation_config.HoursOfOperationConfig"
]


# --- restJson1 ser/de ---
def _serialize_json(value: HoursOfOperationConfigList) -> list:
    import capo_connect.types.hours_of_operation_config

    out: list = []
    for item in value:
        out.append(capo_connect.types.hours_of_operation_config._serialize_json(item))
    return out


def _deserialize_json(data: list) -> HoursOfOperationConfigList:
    import capo_connect.types.hours_of_operation_config

    out: HoursOfOperationConfigList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connect.types.hours_of_operation_config._deserialize_json(item))
    return out
