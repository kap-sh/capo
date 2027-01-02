"""Generated from Smithy shape ``com.amazonaws.omics#ConfigurationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_omics.types.configuration_list_item

ConfigurationList: TypeAlias = list[
    "capo_omics.types.configuration_list_item.ConfigurationListItem"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ConfigurationList:
    import capo_omics.types.configuration_list_item

    out: ConfigurationList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_omics.types.configuration_list_item._deserialize_json(item))
    return out
