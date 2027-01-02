"""Generated from Smithy shape ``com.amazonaws.redshift#ClusterParameterStatusList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_redshift._protocol.xml import Element

if TYPE_CHECKING:
    import capo_redshift.types.cluster_parameter_status

ClusterParameterStatusList: TypeAlias = list[
    "capo_redshift.types.cluster_parameter_status.ClusterParameterStatus"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> ClusterParameterStatusList:
    import capo_redshift.types.cluster_parameter_status

    out: ClusterParameterStatusList = []
    for child in el.findall("member"):
        out.append(
            capo_redshift.types.cluster_parameter_status._deserialize_query(child)
        )
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> ClusterParameterStatusList:
    import capo_redshift.types.cluster_parameter_status

    out: ClusterParameterStatusList = []
    for child in parent.findall(tag):
        out.append(
            capo_redshift.types.cluster_parameter_status._deserialize_query(child)
        )
    return out
