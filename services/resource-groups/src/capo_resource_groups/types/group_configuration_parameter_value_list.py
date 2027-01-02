"""Generated from Smithy shape ``com.amazonaws.resourcegroups#GroupConfigurationParameterValueList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_resource_groups.types.group_configuration_parameter_value

GroupConfigurationParameterValueList: TypeAlias = list[
    "capo_resource_groups.types.group_configuration_parameter_value.GroupConfigurationParameterValue"
]


# --- restJson1 ser/de ---
def _serialize_json(value: GroupConfigurationParameterValueList) -> list:
    return list(value)


def _deserialize_json(data: list) -> GroupConfigurationParameterValueList:
    return [item for item in data if item is not None]
