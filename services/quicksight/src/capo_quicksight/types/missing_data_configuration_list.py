"""Generated from Smithy shape ``com.amazonaws.quicksight#MissingDataConfigurationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.missing_data_configuration

MissingDataConfigurationList: TypeAlias = list[
    "capo_quicksight.types.missing_data_configuration.MissingDataConfiguration"
]


# --- restJson1 ser/de ---
def _serialize_json(value: MissingDataConfigurationList) -> list:
    import capo_quicksight.types.missing_data_configuration

    out: list = []
    for item in value:
        out.append(
            capo_quicksight.types.missing_data_configuration._serialize_json(item)
        )
    return out


def _deserialize_json(data: list) -> MissingDataConfigurationList:
    import capo_quicksight.types.missing_data_configuration

    out: MissingDataConfigurationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_quicksight.types.missing_data_configuration._deserialize_json(item)
        )
    return out
