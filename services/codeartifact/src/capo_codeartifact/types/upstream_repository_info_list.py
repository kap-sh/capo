"""Generated from Smithy shape ``com.amazonaws.codeartifact#UpstreamRepositoryInfoList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codeartifact.types.upstream_repository_info

UpstreamRepositoryInfoList: TypeAlias = list[
    "capo_codeartifact.types.upstream_repository_info.UpstreamRepositoryInfo"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> UpstreamRepositoryInfoList:
    import capo_codeartifact.types.upstream_repository_info

    out: UpstreamRepositoryInfoList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_codeartifact.types.upstream_repository_info._deserialize_json(item)
        )
    return out
