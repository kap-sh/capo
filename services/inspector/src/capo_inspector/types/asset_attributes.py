"""Generated from Smithy shape ``com.amazonaws.inspector#AssetAttributes``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_inspector.types.agent_id
    import capo_inspector.types.ami_id
    import capo_inspector.types.auto_scaling_group
    import capo_inspector.types.hostname
    import capo_inspector.types.ipv4_address_list
    import capo_inspector.types.network_interfaces
    import capo_inspector.types.numeric_version
    import capo_inspector.types.tags


class AssetAttributes(TypedDict, closed=True):
    schema_version: "capo_inspector.types.numeric_version.NumericVersion"
    """<p>The schema version of this data type.</p>"""
    agent_id: NotRequired["capo_inspector.types.agent_id.AgentId"]
    """<p>The ID of the agent that is installed on the EC2 instance where the finding is generated.</p>"""
    auto_scaling_group: NotRequired[
        "capo_inspector.types.auto_scaling_group.AutoScalingGroup"
    ]
    """<p>The Auto Scaling group of the EC2 instance where the finding is generated.</p>"""
    ami_id: NotRequired["capo_inspector.types.ami_id.AmiId"]
    """<p>The ID of the Amazon Machine Image (AMI) that is installed on the EC2 instance where the finding is generated.</p>"""
    hostname: NotRequired["capo_inspector.types.hostname.Hostname"]
    """<p>The hostname of the EC2 instance where the finding is generated.</p>"""
    ipv4_addresses: NotRequired[
        "capo_inspector.types.ipv4_address_list.Ipv4AddressList"
    ]
    """<p>The list of IP v4 addresses of the EC2 instance where the finding is generated.</p>"""
    tags: NotRequired["capo_inspector.types.tags.Tags"]
    """<p>The tags related to the EC2 instance where the finding is generated.</p>"""
    network_interfaces: NotRequired[
        "capo_inspector.types.network_interfaces.NetworkInterfaces"
    ]
    """<p>An array of the network interfaces interacting with the EC2 instance where the finding is generated.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AssetAttributes:
    out: AssetAttributes = {}  # type: ignore[typeddict-item]
    if data.get("schemaVersion") is not None:
        out["schema_version"] = data["schemaVersion"]
    else:
        out["schema_version"] = 0
    if data.get("agentId") is not None:
        out["agent_id"] = data["agentId"]
    if data.get("autoScalingGroup") is not None:
        out["auto_scaling_group"] = data["autoScalingGroup"]
    if data.get("amiId") is not None:
        out["ami_id"] = data["amiId"]
    if data.get("hostname") is not None:
        out["hostname"] = data["hostname"]
    if data.get("ipv4Addresses") is not None:
        import capo_inspector.types.ipv4_address_list

        out["ipv4_addresses"] = (
            capo_inspector.types.ipv4_address_list._deserialize_aws_json_1_1(
                data["ipv4Addresses"]
            )
        )
    if data.get("tags") is not None:
        import capo_inspector.types.tags

        out["tags"] = capo_inspector.types.tags._deserialize_aws_json_1_1(data["tags"])
    if data.get("networkInterfaces") is not None:
        import capo_inspector.types.network_interfaces

        out["network_interfaces"] = (
            capo_inspector.types.network_interfaces._deserialize_aws_json_1_1(
                data["networkInterfaces"]
            )
        )
    return out
