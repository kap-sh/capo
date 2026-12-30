"""Generated from Smithy shape ``com.amazonaws.rds#BlueGreenDeploymentTaskList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.blue_green_deployment_task

BlueGreenDeploymentTaskList: TypeAlias = list[
    "capo_rds.types.blue_green_deployment_task.BlueGreenDeploymentTask"
]


# --- awsQuery ser/de ---
def deserialize_query(el: Element) -> BlueGreenDeploymentTaskList:
    import capo_rds.types.blue_green_deployment_task

    out: BlueGreenDeploymentTaskList = []
    for child in el.findall("member"):
        out.append(capo_rds.types.blue_green_deployment_task.deserialize_query(child))
    return out


def deserialize_query_flat(parent: Element, tag: str) -> BlueGreenDeploymentTaskList:
    import capo_rds.types.blue_green_deployment_task

    out: BlueGreenDeploymentTaskList = []
    for child in parent.findall(tag):
        out.append(capo_rds.types.blue_green_deployment_task.deserialize_query(child))
    return out
