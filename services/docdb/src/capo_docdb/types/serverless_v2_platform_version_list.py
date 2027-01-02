"""Generated from Smithy shape ``com.amazonaws.docdb#ServerlessV2PlatformVersionList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_docdb._protocol.xml import Element

if TYPE_CHECKING:
    import capo_docdb.types.serverless_v2_platform_version_info

ServerlessV2PlatformVersionList: TypeAlias = list[
    "capo_docdb.types.serverless_v2_platform_version_info.ServerlessV2PlatformVersionInfo"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> ServerlessV2PlatformVersionList:
    import capo_docdb.types.serverless_v2_platform_version_info

    out: ServerlessV2PlatformVersionList = []
    for child in el.findall("ServerlessV2PlatformVersionInfo"):
        out.append(
            capo_docdb.types.serverless_v2_platform_version_info._deserialize_query(
                child
            )
        )
    return out


def _deserialize_query_flat(
    parent: Element, tag: str
) -> ServerlessV2PlatformVersionList:
    import capo_docdb.types.serverless_v2_platform_version_info

    out: ServerlessV2PlatformVersionList = []
    for child in parent.findall(tag):
        out.append(
            capo_docdb.types.serverless_v2_platform_version_info._deserialize_query(
                child
            )
        )
    return out
