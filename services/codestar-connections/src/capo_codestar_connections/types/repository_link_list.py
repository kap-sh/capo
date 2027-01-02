"""Generated from Smithy shape ``com.amazonaws.codestarconnections#RepositoryLinkList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codestar_connections.types.repository_link_info

RepositoryLinkList: TypeAlias = list[
    "capo_codestar_connections.types.repository_link_info.RepositoryLinkInfo"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> RepositoryLinkList:
    import capo_codestar_connections.types.repository_link_info

    out: RepositoryLinkList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_codestar_connections.types.repository_link_info._deserialize_aws_json_1_0(
                item
            )
        )
    return out
