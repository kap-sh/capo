"""Generated from Smithy shape ``com.amazonaws.opensearch#EnvironmentInfoList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_opensearch.types.environment_info

EnvironmentInfoList: TypeAlias = list[
    "capo_opensearch.types.environment_info.EnvironmentInfo"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> EnvironmentInfoList:
    import capo_opensearch.types.environment_info

    out: EnvironmentInfoList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_opensearch.types.environment_info._deserialize_json(item))
    return out
