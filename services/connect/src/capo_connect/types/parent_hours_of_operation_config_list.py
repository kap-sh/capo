"""Generated from Smithy shape ``com.amazonaws.connect#ParentHoursOfOperationConfigList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.parent_hours_of_operation_config

ParentHoursOfOperationConfigList: TypeAlias = list[
    "capo_connect.types.parent_hours_of_operation_config.ParentHoursOfOperationConfig"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ParentHoursOfOperationConfigList) -> list:
    import capo_connect.types.parent_hours_of_operation_config

    out: list = []
    for item in value:
        out.append(
            capo_connect.types.parent_hours_of_operation_config._serialize_json(item)
        )
    return out
