"""Generated from Smithy shape ``com.amazonaws.securityhub#ResourceTagList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.resource_tag

ResourceTagList: TypeAlias = list["capo_securityhub.types.resource_tag.ResourceTag"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ResourceTagList:
    import capo_securityhub.types.resource_tag

    out: ResourceTagList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_securityhub.types.resource_tag._deserialize_json(item))
    return out
