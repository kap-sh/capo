"""Generated from Smithy shape ``com.amazonaws.emr#Instance``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr.types.ebs_volume_list
    import capo_emr.types.instance_fleet_id
    import capo_emr.types.instance_id
    import capo_emr.types.instance_status
    import capo_emr.types.instance_type
    import capo_emr.types.market_type
    import capo_emr.types.string


class Instance(TypedDict, closed=True):
    id: NotRequired["capo_emr.types.instance_id.InstanceId"]
    """<p>The unique identifier for the instance in Amazon EMR.</p>"""
    ec2_instance_id: NotRequired["capo_emr.types.instance_id.InstanceId"]
    """<p>The unique identifier of the instance in Amazon EC2.</p>"""
    public_dns_name: NotRequired["capo_emr.types.string.String"]
    """<p>The public DNS name of the instance.</p>"""
    public_ip_address: NotRequired["capo_emr.types.string.String"]
    """<p>The public IP address of the instance.</p>"""
    private_dns_name: NotRequired["capo_emr.types.string.String"]
    """<p>The private DNS name of the instance.</p>"""
    private_ip_address: NotRequired["capo_emr.types.string.String"]
    """<p>The private IP address of the instance.</p>"""
    status: NotRequired["capo_emr.types.instance_status.InstanceStatus"]
    """<p>The current status of the instance.</p>"""
    instance_group_id: NotRequired["capo_emr.types.string.String"]
    """<p>The identifier of the instance group to which this instance belongs.</p>"""
    instance_fleet_id: NotRequired["capo_emr.types.instance_fleet_id.InstanceFleetId"]
    """<p>The unique identifier of the instance fleet to which an Amazon EC2 instance belongs.</p>"""
    market: NotRequired["capo_emr.types.market_type.MarketType"]
    """<p>The instance purchasing option. Valid values are <code>ON_DEMAND</code> or <code>SPOT</code>. </p>"""
    instance_type: NotRequired["capo_emr.types.instance_type.InstanceType"]
    """<p>The Amazon EC2 instance type, for example <code>m3.xlarge</code>.</p>"""
    ebs_volumes: NotRequired["capo_emr.types.ebs_volume_list.EbsVolumeList"]
    """<p>The list of Amazon EBS volumes that are attached to this instance.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> Instance:
    out: Instance = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("Ec2InstanceId") is not None:
        out["ec2_instance_id"] = data["Ec2InstanceId"]
    if data.get("PublicDnsName") is not None:
        out["public_dns_name"] = data["PublicDnsName"]
    if data.get("PublicIpAddress") is not None:
        out["public_ip_address"] = data["PublicIpAddress"]
    if data.get("PrivateDnsName") is not None:
        out["private_dns_name"] = data["PrivateDnsName"]
    if data.get("PrivateIpAddress") is not None:
        out["private_ip_address"] = data["PrivateIpAddress"]
    if data.get("Status") is not None:
        import capo_emr.types.instance_status

        out["status"] = capo_emr.types.instance_status._deserialize_aws_json_1_1(
            data["Status"]
        )
    if data.get("InstanceGroupId") is not None:
        out["instance_group_id"] = data["InstanceGroupId"]
    if data.get("InstanceFleetId") is not None:
        out["instance_fleet_id"] = data["InstanceFleetId"]
    if data.get("Market") is not None:
        import capo_emr.types.market_type

        out["market"] = capo_emr.types.market_type._deserialize_aws_json_1_1(
            data["Market"]
        )
    if data.get("InstanceType") is not None:
        out["instance_type"] = data["InstanceType"]
    if data.get("EbsVolumes") is not None:
        import capo_emr.types.ebs_volume_list

        out["ebs_volumes"] = capo_emr.types.ebs_volume_list._deserialize_aws_json_1_1(
            data["EbsVolumes"]
        )
    return out
