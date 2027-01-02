"""Generated from Smithy shape ``com.amazonaws.connect#HoursOfOperationOverrideConfigList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.hours_of_operation_override_config

HoursOfOperationOverrideConfigList: TypeAlias = list[
    "capo_connect.types.hours_of_operation_override_config.HoursOfOperationOverrideConfig"
]


# --- restJson1 ser/de ---
def _serialize_json(value: HoursOfOperationOverrideConfigList) -> list:
    import capo_connect.types.hours_of_operation_override_config

    out: list = []
    for item in value:
        out.append(
            capo_connect.types.hours_of_operation_override_config._serialize_json(item)
        )
    return out


def _deserialize_json(data: list) -> HoursOfOperationOverrideConfigList:
    import capo_connect.types.hours_of_operation_override_config

    out: HoursOfOperationOverrideConfigList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_connect.types.hours_of_operation_override_config._deserialize_json(
                item
            )
        )
    return out
