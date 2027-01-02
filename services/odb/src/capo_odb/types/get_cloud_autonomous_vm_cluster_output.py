"""Generated from Smithy shape ``com.amazonaws.odb#GetCloudAutonomousVmClusterOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_odb.types.cloud_autonomous_vm_cluster


class GetCloudAutonomousVmClusterOutput(TypedDict, closed=True):
    cloud_autonomous_vm_cluster: NotRequired[
        "capo_odb.types.cloud_autonomous_vm_cluster.CloudAutonomousVmCluster"
    ]
    """<p>The details of the requested Autonomous VM cluster.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> GetCloudAutonomousVmClusterOutput:
    out: GetCloudAutonomousVmClusterOutput = {}  # type: ignore[typeddict-item]
    if data.get("cloudAutonomousVmCluster") is not None:
        import capo_odb.types.cloud_autonomous_vm_cluster

        out["cloud_autonomous_vm_cluster"] = (
            capo_odb.types.cloud_autonomous_vm_cluster._deserialize_aws_json_1_0(
                data["cloudAutonomousVmCluster"]
            )
        )
    return out
