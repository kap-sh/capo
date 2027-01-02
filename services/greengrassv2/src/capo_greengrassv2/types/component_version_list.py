"""Generated from Smithy shape ``com.amazonaws.greengrassv2#ComponentVersionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_greengrassv2.types.component_version_list_item

ComponentVersionList: TypeAlias = list[
    "capo_greengrassv2.types.component_version_list_item.ComponentVersionListItem"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ComponentVersionList:
    import capo_greengrassv2.types.component_version_list_item

    out: ComponentVersionList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_greengrassv2.types.component_version_list_item._deserialize_json(item)
        )
    return out
