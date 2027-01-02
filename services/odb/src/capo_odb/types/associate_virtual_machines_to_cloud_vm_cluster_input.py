"""Generated from Smithy shape ``com.amazonaws.odb#AssociateVirtualMachinesToCloudVmClusterInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_odb.types.resource_id
    import capo_odb.types.string_list


class AssociateVirtualMachinesToCloudVmClusterInput(TypedDict, closed=True):
    cloud_vm_cluster_id: "capo_odb.types.resource_id.ResourceId"
    """<p>The unique identifier of the VM cluster to add virtual machines to.</p>"""
    db_servers: "capo_odb.types.string_list.StringList"
    """<p>The list of database server IDs for the virtual machines to add to the VM cluster.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(
    value: AssociateVirtualMachinesToCloudVmClusterInput,
) -> dict:
    out: dict = {}
    out["cloudVmClusterId"] = value["cloud_vm_cluster_id"]
    import capo_odb.types.string_list

    out["dbServers"] = capo_odb.types.string_list._serialize_aws_json_1_0(
        value["db_servers"]
    )
    return out
