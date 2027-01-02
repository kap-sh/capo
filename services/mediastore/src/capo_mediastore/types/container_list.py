"""Generated from Smithy shape ``com.amazonaws.mediastore#ContainerList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediastore.types.container

ContainerList: TypeAlias = list["capo_mediastore.types.container.Container"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ContainerList:
    import capo_mediastore.types.container

    out: ContainerList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mediastore.types.container._deserialize_aws_json_1_1(item))
    return out
