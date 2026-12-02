"""Generated from Smithy shape ``com.amazonaws.ec2#CreateSecondaryNetworkRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.availability_zone_id
    import capo_ec2.types.availability_zone_name
    import capo_ec2.types.boolean
    import capo_ec2.types.boxed_integer
    import capo_ec2.types.secondary_network_type
    import capo_ec2.types.secondary_network_vlan_mode
    import capo_ec2.types.string
    import capo_ec2.types.tag_specification_list


class CreateSecondaryNetworkRequest(TypedDict, closed=True):
    client_token: NotRequired["capo_ec2.types.string.String"]
    """<p>Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more information, see <a href="https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html">Ensure Idempotency</a>.</p>"""
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""
    ipv4_cidr_block: NotRequired["capo_ec2.types.string.String"]
    """<p>The IPv4 CIDR block for the secondary network. The allowed size for the CIDR block is between /28 netmask (16 IP addresses) and /12 netmask (1,048,576 IP addresses). Required for <code>rdma</code> secondary networks, and not supported for <code>virtual-edge</code> secondary networks.</p>"""
    network_type: NotRequired[
        "capo_ec2.types.secondary_network_type.SecondaryNetworkType"
    ]
    """<p>The type of secondary network. To create a virtual edge network, specify <code>virtual-edge</code>.</p>"""
    vlan_mode: NotRequired[
        "capo_ec2.types.secondary_network_vlan_mode.SecondaryNetworkVlanMode"
    ]
    """<p>The VLAN mode of the secondary network. Required for <code>virtual-edge</code> secondary networks, and not supported for <code>rdma</code> secondary networks.</p>"""
    tag_specifications: NotRequired[
        "capo_ec2.types.tag_specification_list.TagSpecificationList"
    ]
    """<p>The tags to assign to the secondary network.</p>"""
    availability_zone: NotRequired[
        "capo_ec2.types.availability_zone_name.AvailabilityZoneName"
    ]
    """<p>The Availability Zone or Local Zone where you run the secondary network. You must specify either <code>AvailabilityZone</code> or <code>AvailabilityZoneId</code>, but not both. Supported only for <code>virtual-edge</code> secondary networks.</p>"""
    availability_zone_id: NotRequired[
        "capo_ec2.types.availability_zone_id.AvailabilityZoneId"
    ]
    """<p>The ID of the Availability Zone or Local Zone where you run the secondary network. You must specify either <code>AvailabilityZone</code> or <code>AvailabilityZoneId</code>, but not both. This option is preferred over <code>AvailabilityZone</code> because it provides a consistent identifier across Amazon Web Services accounts. Supported only for <code>virtual-edge</code> secondary networks.</p>"""
    default_native_vlan: NotRequired["capo_ec2.types.boxed_integer.BoxedInteger"]
    """<p>The default native VLAN ID for the secondary network. Secondary subnets that you create in the secondary network use this VLAN. Valid values are from 1 to 4094. The default is 1. Supported only for <code>virtual-edge</code> secondary networks.</p>"""


# --- ec2Query ser/de ---
def serialize_ec2_query(
    value: CreateSecondaryNetworkRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "client_token" in value:
        pairs.append((f"{key_prefix}ClientToken", str(value["client_token"])))
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
    if "ipv4_cidr_block" in value:
        pairs.append((f"{key_prefix}Ipv4CidrBlock", str(value["ipv4_cidr_block"])))
    if "network_type" in value:
        import capo_ec2.types.secondary_network_type

        capo_ec2.types.secondary_network_type.serialize_ec2_query(
            value["network_type"], pairs, f"{key_prefix}NetworkType"
        )
    if "vlan_mode" in value:
        import capo_ec2.types.secondary_network_vlan_mode

        capo_ec2.types.secondary_network_vlan_mode.serialize_ec2_query(
            value["vlan_mode"], pairs, f"{key_prefix}VlanMode"
        )
    if "tag_specifications" in value:
        import capo_ec2.types.tag_specification_list

        capo_ec2.types.tag_specification_list.serialize_ec2_query(
            value["tag_specifications"], pairs, f"{key_prefix}TagSpecification"
        )
    if "availability_zone" in value:
        pairs.append((f"{key_prefix}AvailabilityZone", str(value["availability_zone"])))
    if "availability_zone_id" in value:
        pairs.append(
            (f"{key_prefix}AvailabilityZoneId", str(value["availability_zone_id"]))
        )
    if "default_native_vlan" in value:
        pairs.append(
            (f"{key_prefix}DefaultNativeVlan", str(value["default_native_vlan"]))
        )


def deserialize_ec2_query(el: Element) -> CreateSecondaryNetworkRequest:
    out: CreateSecondaryNetworkRequest = {}  # type: ignore[typeddict-item]
    child_client_token = el.find("ClientToken")
    if child_client_token is not None:
        out["client_token"] = str(child_client_token.text or "")
    child_dry_run = el.find("DryRun")
    if child_dry_run is not None:
        out["dry_run"] = (child_dry_run.text or "").lower() == "true"
    child_ipv4_cidr_block = el.find("Ipv4CidrBlock")
    if child_ipv4_cidr_block is not None:
        out["ipv4_cidr_block"] = str(child_ipv4_cidr_block.text or "")
    child_network_type = el.find("NetworkType")
    if child_network_type is not None:
        import capo_ec2.types.secondary_network_type

        out["network_type"] = (
            capo_ec2.types.secondary_network_type.deserialize_ec2_query(
                child_network_type
            )
        )
    child_vlan_mode = el.find("VlanMode")
    if child_vlan_mode is not None:
        import capo_ec2.types.secondary_network_vlan_mode

        out["vlan_mode"] = (
            capo_ec2.types.secondary_network_vlan_mode.deserialize_ec2_query(
                child_vlan_mode
            )
        )
    child_tag_specifications = el.find("TagSpecification")
    if child_tag_specifications is not None:
        import capo_ec2.types.tag_specification_list

        out["tag_specifications"] = (
            capo_ec2.types.tag_specification_list.deserialize_ec2_query(
                child_tag_specifications
            )
        )
    child_availability_zone = el.find("AvailabilityZone")
    if child_availability_zone is not None:
        out["availability_zone"] = str(child_availability_zone.text or "")
    child_availability_zone_id = el.find("AvailabilityZoneId")
    if child_availability_zone_id is not None:
        out["availability_zone_id"] = str(child_availability_zone_id.text or "")
    child_default_native_vlan = el.find("DefaultNativeVlan")
    if child_default_native_vlan is not None:
        out["default_native_vlan"] = int(child_default_native_vlan.text or "")
    return out
