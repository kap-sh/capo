"""Generated from Smithy shape ``com.amazonaws.redshift#ModifyClusterSubnetGroupResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_redshift._protocol.xml import Element

if TYPE_CHECKING:
    import capo_redshift.types.cluster_subnet_group


class ModifyClusterSubnetGroupResult(TypedDict, closed=True):
    cluster_subnet_group: NotRequired[
        "capo_redshift.types.cluster_subnet_group.ClusterSubnetGroup"
    ]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> ModifyClusterSubnetGroupResult:
    out: ModifyClusterSubnetGroupResult = {}  # type: ignore[typeddict-item]
    child_cluster_subnet_group = el.find("ClusterSubnetGroup")
    if child_cluster_subnet_group is not None:
        import capo_redshift.types.cluster_subnet_group

        out["cluster_subnet_group"] = (
            capo_redshift.types.cluster_subnet_group._deserialize_query(
                child_cluster_subnet_group
            )
        )
    return out
