"""Generated from Smithy shape ``com.amazonaws.neptune#GlobalClusterMemberList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_neptune._protocol.xml import Element

if TYPE_CHECKING:
    import capo_neptune.types.global_cluster_member

GlobalClusterMemberList: TypeAlias = list[
    "capo_neptune.types.global_cluster_member.GlobalClusterMember"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> GlobalClusterMemberList:
    import capo_neptune.types.global_cluster_member

    out: GlobalClusterMemberList = []
    for child in el.findall("GlobalClusterMember"):
        out.append(capo_neptune.types.global_cluster_member._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> GlobalClusterMemberList:
    import capo_neptune.types.global_cluster_member

    out: GlobalClusterMemberList = []
    for child in parent.findall(tag):
        out.append(capo_neptune.types.global_cluster_member._deserialize_query(child))
    return out
