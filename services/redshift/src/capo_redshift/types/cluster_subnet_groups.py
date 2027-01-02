"""Generated from Smithy shape ``com.amazonaws.redshift#ClusterSubnetGroups``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_redshift._protocol.xml import Element

if TYPE_CHECKING:
    import capo_redshift.types.cluster_subnet_group

ClusterSubnetGroups: TypeAlias = list[
    "capo_redshift.types.cluster_subnet_group.ClusterSubnetGroup"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> ClusterSubnetGroups:
    import capo_redshift.types.cluster_subnet_group

    out: ClusterSubnetGroups = []
    for child in el.findall("ClusterSubnetGroup"):
        out.append(capo_redshift.types.cluster_subnet_group._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> ClusterSubnetGroups:
    import capo_redshift.types.cluster_subnet_group

    out: ClusterSubnetGroups = []
    for child in parent.findall(tag):
        out.append(capo_redshift.types.cluster_subnet_group._deserialize_query(child))
    return out
