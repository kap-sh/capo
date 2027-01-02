"""Generated from Smithy shape ``com.amazonaws.evs#InitialVlans``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_evs.types.initial_vlan_info
    import capo_evs.types.network_acl_id


class InitialVlans(TypedDict, closed=True):
    vmk_management: "capo_evs.types.initial_vlan_info.InitialVlanInfo"
    """<p> The host VMkernel management VLAN subnet. This VLAN subnet carries traffic for managing ESX hosts and communicating with VMware vCenter Server.</p>"""
    vm_management: "capo_evs.types.initial_vlan_info.InitialVlanInfo"
    """<p>The VM management VLAN subnet. This VLAN subnet carries traffic for vSphere virtual machines.</p>"""
    v_motion: "capo_evs.types.initial_vlan_info.InitialVlanInfo"
    """<p> The vMotion VLAN subnet. This VLAN subnet carries traffic for vSphere vMotion.</p>"""
    v_san: "capo_evs.types.initial_vlan_info.InitialVlanInfo"
    """<p> The vSAN VLAN subnet. This VLAN subnet carries the communication between ESX hosts to implement a vSAN shared storage pool.</p>"""
    v_tep: "capo_evs.types.initial_vlan_info.InitialVlanInfo"
    """<p> The VTEP VLAN subnet. This VLAN subnet handles internal network traffic between virtual machines within a VCF instance.</p>"""
    edge_v_tep: "capo_evs.types.initial_vlan_info.InitialVlanInfo"
    """<p>The edge VTEP VLAN subnet. This VLAN subnet manages traffic flowing between the internal network and external networks, including internet access and other site connections.</p>"""
    nsx_uplink: "capo_evs.types.initial_vlan_info.InitialVlanInfo"
    """<p> The NSX uplink VLAN subnet. This VLAN subnet allows connectivity to the NSX overlay network.</p>"""
    hcx: "capo_evs.types.initial_vlan_info.InitialVlanInfo"
    """<p>The HCX VLAN subnet. This VLAN subnet allows the HCX Interconnnect (IX) and HCX Network Extension (NE) to reach their peers and enable HCX Service Mesh creation.</p> <p>If you plan to use a public HCX VLAN subnet, the following requirements must be met:</p> <ul> <li> <p>Must have a /28 netmask and be allocated from the IPAM public pool. Required for HCX internet access configuration.</p> </li> <li> <p>The HCX public VLAN CIDR block must be added to the VPC as a secondary CIDR block.</p> </li> <li> <p>Must have at least two Elastic IP addresses to be allocated from the public IPAM pool for HCX components.</p> </li> </ul>"""
    expansion_vlan1: "capo_evs.types.initial_vlan_info.InitialVlanInfo"
    """<p>An additional VLAN subnet that can be used to extend VCF capabilities once configured. For example, you can configure an expansion VLAN subnet to use NSX Federation for centralized management and synchronization of multiple NSX deployments across different locations.</p>"""
    expansion_vlan2: "capo_evs.types.initial_vlan_info.InitialVlanInfo"
    """<p>An additional VLAN subnet that can be used to extend VCF capabilities once configured. For example, you can configure an expansion VLAN subnet to use NSX Federation for centralized management and synchronization of multiple NSX deployments across different locations.</p>"""
    is_hcx_public: "bool"
    """<p>Determines if the HCX VLAN that Amazon EVS provisions is public or private.</p>"""
    hcx_network_acl_id: NotRequired["capo_evs.types.network_acl_id.NetworkAclId"]
    """<p>A unique ID for a network access control list that the HCX VLAN uses. Required when <code>isHcxPublic</code> is set to <code>true</code>.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: InitialVlans) -> dict:
    out: dict = {}
    import capo_evs.types.initial_vlan_info

    out["vmkManagement"] = capo_evs.types.initial_vlan_info._serialize_aws_json_1_0(
        value["vmk_management"]
    )
    import capo_evs.types.initial_vlan_info

    out["vmManagement"] = capo_evs.types.initial_vlan_info._serialize_aws_json_1_0(
        value["vm_management"]
    )
    import capo_evs.types.initial_vlan_info

    out["vMotion"] = capo_evs.types.initial_vlan_info._serialize_aws_json_1_0(
        value["v_motion"]
    )
    import capo_evs.types.initial_vlan_info

    out["vSan"] = capo_evs.types.initial_vlan_info._serialize_aws_json_1_0(
        value["v_san"]
    )
    import capo_evs.types.initial_vlan_info

    out["vTep"] = capo_evs.types.initial_vlan_info._serialize_aws_json_1_0(
        value["v_tep"]
    )
    import capo_evs.types.initial_vlan_info

    out["edgeVTep"] = capo_evs.types.initial_vlan_info._serialize_aws_json_1_0(
        value["edge_v_tep"]
    )
    import capo_evs.types.initial_vlan_info

    out["nsxUplink"] = capo_evs.types.initial_vlan_info._serialize_aws_json_1_0(
        value["nsx_uplink"]
    )
    import capo_evs.types.initial_vlan_info

    out["hcx"] = capo_evs.types.initial_vlan_info._serialize_aws_json_1_0(value["hcx"])
    import capo_evs.types.initial_vlan_info

    out["expansionVlan1"] = capo_evs.types.initial_vlan_info._serialize_aws_json_1_0(
        value["expansion_vlan1"]
    )
    import capo_evs.types.initial_vlan_info

    out["expansionVlan2"] = capo_evs.types.initial_vlan_info._serialize_aws_json_1_0(
        value["expansion_vlan2"]
    )
    out["isHcxPublic"] = value.get("is_hcx_public", False)
    if "hcx_network_acl_id" in value:
        out["hcxNetworkAclId"] = value["hcx_network_acl_id"]
    return out
