"""Generated from Smithy shape ``com.amazonaws.odb#CloudExadataInfrastructureUnallocatedResources``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_odb.types.cloud_autonomous_vm_cluster_resource_details_list
    import capo_odb.types.resource_id_or_arn


class CloudExadataInfrastructureUnallocatedResources(TypedDict, closed=True):
    cloud_autonomous_vm_clusters: NotRequired[
        "capo_odb.types.cloud_autonomous_vm_cluster_resource_details_list.CloudAutonomousVmClusterResourceDetailsList"
    ]
    """<p>A list of Autonomous VM clusters associated with this Cloud Exadata Infrastructure.</p>"""
    cloud_exadata_infrastructure_display_name: NotRequired["str"]
    """<p>The display name of the Cloud Exadata infrastructure.</p>"""
    exadata_storage_in_t_bs: NotRequired["float"]
    """<p>The amount of unallocated Exadata storage available, in terabytes (TB).</p>"""
    cloud_exadata_infrastructure_id: NotRequired[
        "capo_odb.types.resource_id_or_arn.ResourceIdOrArn"
    ]
    """<p>The unique identifier of the Cloud Exadata infrastructure.</p>"""
    local_storage_in_g_bs: NotRequired["int"]
    """<p>The amount of unallocated local storage available, in gigabytes (GB).</p>"""
    memory_in_g_bs: NotRequired["int"]
    """<p>The amount of unallocated memory available, in gigabytes (GB).</p>"""
    ocpus: NotRequired["int"]
    """<p>The number of unallocated Oracle CPU Units (OCPUs) available.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(
    data: dict,
) -> CloudExadataInfrastructureUnallocatedResources:
    out: CloudExadataInfrastructureUnallocatedResources = {}  # type: ignore[typeddict-item]
    if data.get("cloudAutonomousVmClusters") is not None:
        import capo_odb.types.cloud_autonomous_vm_cluster_resource_details_list

        out["cloud_autonomous_vm_clusters"] = (
            capo_odb.types.cloud_autonomous_vm_cluster_resource_details_list._deserialize_aws_json_1_0(
                data["cloudAutonomousVmClusters"]
            )
        )
    if data.get("cloudExadataInfrastructureDisplayName") is not None:
        out["cloud_exadata_infrastructure_display_name"] = data[
            "cloudExadataInfrastructureDisplayName"
        ]
    if data.get("exadataStorageInTBs") is not None:
        out["exadata_storage_in_t_bs"] = float(data["exadataStorageInTBs"])
    if data.get("cloudExadataInfrastructureId") is not None:
        out["cloud_exadata_infrastructure_id"] = data["cloudExadataInfrastructureId"]
    if data.get("localStorageInGBs") is not None:
        out["local_storage_in_g_bs"] = data["localStorageInGBs"]
    if data.get("memoryInGBs") is not None:
        out["memory_in_g_bs"] = data["memoryInGBs"]
    if data.get("ocpus") is not None:
        out["ocpus"] = data["ocpus"]
    return out
