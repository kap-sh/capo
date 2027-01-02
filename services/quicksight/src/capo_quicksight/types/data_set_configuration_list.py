"""Generated from Smithy shape ``com.amazonaws.quicksight#DataSetConfigurationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.data_set_configuration

DataSetConfigurationList: TypeAlias = list[
    "capo_quicksight.types.data_set_configuration.DataSetConfiguration"
]


# --- restJson1 ser/de ---
def _serialize_json(value: DataSetConfigurationList) -> list:
    import capo_quicksight.types.data_set_configuration

    out: list = []
    for item in value:
        out.append(capo_quicksight.types.data_set_configuration._serialize_json(item))
    return out


def _deserialize_json(data: list) -> DataSetConfigurationList:
    import capo_quicksight.types.data_set_configuration

    out: DataSetConfigurationList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_quicksight.types.data_set_configuration._deserialize_json(item))
    return out
