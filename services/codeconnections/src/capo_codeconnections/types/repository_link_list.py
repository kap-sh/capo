"""Generated from Smithy shape ``com.amazonaws.codeconnections#RepositoryLinkList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codeconnections.types.repository_link_info

RepositoryLinkList: TypeAlias = list[
    "capo_codeconnections.types.repository_link_info.RepositoryLinkInfo"
]


# --- awsJson1_0 ser/de ---
def deserialize_aws_json_1_0(data: list) -> RepositoryLinkList:
    import capo_codeconnections.types.repository_link_info

    out: RepositoryLinkList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_codeconnections.types.repository_link_info.deserialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def deserialize_cbor(data: list) -> RepositoryLinkList:
    import capo_codeconnections.types.repository_link_info

    out: RepositoryLinkList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_codeconnections.types.repository_link_info.deserialize_cbor(item)
        )
    return out
