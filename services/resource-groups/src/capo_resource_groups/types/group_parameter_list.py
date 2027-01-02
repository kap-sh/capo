"""Generated from Smithy shape ``com.amazonaws.resourcegroups#GroupParameterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_resource_groups.types.group_configuration_parameter

GroupParameterList: TypeAlias = list[
    "capo_resource_groups.types.group_configuration_parameter.GroupConfigurationParameter"
]


# --- restJson1 ser/de ---
def _serialize_json(value: GroupParameterList) -> list:
    import capo_resource_groups.types.group_configuration_parameter

    out: list = []
    for item in value:
        out.append(
            capo_resource_groups.types.group_configuration_parameter._serialize_json(
                item
            )
        )
    return out


def _deserialize_json(data: list) -> GroupParameterList:
    import capo_resource_groups.types.group_configuration_parameter

    out: GroupParameterList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_resource_groups.types.group_configuration_parameter._deserialize_json(
                item
            )
        )
    return out
