"""Generated from Smithy shape ``com.amazonaws.kinesisvideo#MappedResourceConfigurationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kinesis_video.types.mapped_resource_configuration_list_item

MappedResourceConfigurationList: TypeAlias = list[
    "capo_kinesis_video.types.mapped_resource_configuration_list_item.MappedResourceConfigurationListItem"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> MappedResourceConfigurationList:
    import capo_kinesis_video.types.mapped_resource_configuration_list_item

    out: MappedResourceConfigurationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_kinesis_video.types.mapped_resource_configuration_list_item._deserialize_json(
                item
            )
        )
    return out
