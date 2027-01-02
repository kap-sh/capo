"""Generated from Smithy shape ``com.amazonaws.securityhub#ResourceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.resource

ResourceList: TypeAlias = list["capo_securityhub.types.resource.Resource"]


# --- restJson1 ser/de ---
def _serialize_json(value: ResourceList) -> list:
    import capo_securityhub.types.resource

    out: list = []
    for item in value:
        out.append(capo_securityhub.types.resource._serialize_json(item))
    return out


def _deserialize_json(data: list) -> ResourceList:
    import capo_securityhub.types.resource

    out: ResourceList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_securityhub.types.resource._deserialize_json(item))
    return out
