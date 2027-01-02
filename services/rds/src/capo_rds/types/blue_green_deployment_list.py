"""Generated from Smithy shape ``com.amazonaws.rds#BlueGreenDeploymentList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.blue_green_deployment

BlueGreenDeploymentList: TypeAlias = list[
    "capo_rds.types.blue_green_deployment.BlueGreenDeployment"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> BlueGreenDeploymentList:
    import capo_rds.types.blue_green_deployment

    out: BlueGreenDeploymentList = []
    for child in el.findall("member"):
        out.append(capo_rds.types.blue_green_deployment._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> BlueGreenDeploymentList:
    import capo_rds.types.blue_green_deployment

    out: BlueGreenDeploymentList = []
    for child in parent.findall(tag):
        out.append(capo_rds.types.blue_green_deployment._deserialize_query(child))
    return out
