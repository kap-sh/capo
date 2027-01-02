"""Generated from Smithy shape ``com.amazonaws.pcs#Networking``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pcs.types.network_type
    import capo_pcs.types.security_group_id_list
    import capo_pcs.types.subnet_id_list


class Networking(TypedDict, closed=True):
    subnet_ids: NotRequired["capo_pcs.types.subnet_id_list.SubnetIdList"]
    """<p>The ID of the subnet where PCS creates an Elastic Network Interface (ENI) to enable communication between managed controllers and PCS resources. The subnet must have an available IP address, cannot reside in Outposts, Wavelength, or an Amazon Web Services Local Zone.</p> <p> Example: <code>subnet-abcd1234</code> </p>"""
    security_group_ids: NotRequired[
        "capo_pcs.types.security_group_id_list.SecurityGroupIdList"
    ]
    """<p>The list of security group IDs associated with the Elastic Network Interface (ENI) created in subnets.</p> <p>The following rules are required:</p> <ul> <li> <p>Inbound rule 1</p> <ul> <li> <p>Protocol: All</p> </li> <li> <p>Ports: All</p> </li> <li> <p>Source: Self</p> </li> </ul> </li> <li> <p>Outbound rule 1</p> <ul> <li> <p>Protocol: All</p> </li> <li> <p>Ports: All</p> </li> <li> <p>Destination: 0.0.0.0/0 (IPv4) or ::/0 (IPv6)</p> </li> </ul> </li> <li> <p>Outbound rule 2</p> <ul> <li> <p>Protocol: All</p> </li> <li> <p>Ports: All</p> </li> <li> <p>Destination: Self</p> </li> </ul> </li> </ul>"""
    network_type: NotRequired["capo_pcs.types.network_type.NetworkType"]
    """<p>The IP address version the cluster uses. The default is <code>IPV4</code>.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> Networking:
    out: Networking = {}  # type: ignore[typeddict-item]
    if data.get("subnetIds") is not None:
        import capo_pcs.types.subnet_id_list

        out["subnet_ids"] = capo_pcs.types.subnet_id_list._deserialize_aws_json_1_0(
            data["subnetIds"]
        )
    if data.get("securityGroupIds") is not None:
        import capo_pcs.types.security_group_id_list

        out["security_group_ids"] = (
            capo_pcs.types.security_group_id_list._deserialize_aws_json_1_0(
                data["securityGroupIds"]
            )
        )
    if data.get("networkType") is not None:
        import capo_pcs.types.network_type

        out["network_type"] = capo_pcs.types.network_type._deserialize_aws_json_1_0(
            data["networkType"]
        )
    return out
