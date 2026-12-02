"""Generated from Smithy shape ``com.amazonaws.ec2#Vpc``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.block_public_access_states
    import capo_ec2.types.boolean
    import capo_ec2.types.network_firewall_association_set
    import capo_ec2.types.string
    import capo_ec2.types.tag_list
    import capo_ec2.types.tenancy
    import capo_ec2.types.vpc_cidr_block_association_set
    import capo_ec2.types.vpc_encryption_control
    import capo_ec2.types.vpc_ipv6_cidr_block_association_set
    import capo_ec2.types.vpc_state


class Vpc(TypedDict, closed=True):
    owner_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the Amazon Web Services account that owns the VPC.</p>"""
    instance_tenancy: NotRequired["capo_ec2.types.tenancy.Tenancy"]
    """<p>The allowed tenancy of instances launched into the VPC.</p>"""
    ipv6_cidr_block_association_set: NotRequired[
        "capo_ec2.types.vpc_ipv6_cidr_block_association_set.VpcIpv6CidrBlockAssociationSet"
    ]
    """<p>Information about the IPv6 CIDR blocks associated with the VPC.</p>"""
    cidr_block_association_set: NotRequired[
        "capo_ec2.types.vpc_cidr_block_association_set.VpcCidrBlockAssociationSet"
    ]
    """<p>Information about the IPv4 CIDR blocks associated with the VPC.</p>"""
    is_default: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Indicates whether the VPC is the default VPC.</p>"""
    encryption_control: NotRequired[
        "capo_ec2.types.vpc_encryption_control.VpcEncryptionControl"
    ]
    tags: NotRequired["capo_ec2.types.tag_list.TagList"]
    """<p>Any tags assigned to the VPC.</p>"""
    block_public_access_states: NotRequired[
        "capo_ec2.types.block_public_access_states.BlockPublicAccessStates"
    ]
    """<p>The state of VPC Block Public Access (BPA).</p>"""
    network_firewall_associations: NotRequired[
        "capo_ec2.types.network_firewall_association_set.NetworkFirewallAssociationSet"
    ]
    """<p>Information about the firewall associations for the VPC. Automated Internet Firewall, a feature of Amazon Virtual Private Cloud (Amazon VPC), inspects traffic between the VPC and its internet gateway or egress-only internet gateway. This list is empty if the VPC doesn't have a firewall.</p>"""
    vpc_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the VPC.</p>"""
    state: NotRequired["capo_ec2.types.vpc_state.VpcState"]
    """<p>The current state of the VPC.</p>"""
    cidr_block: NotRequired["capo_ec2.types.string.String"]
    """<p>The primary IPv4 CIDR block for the VPC.</p>"""
    dhcp_options_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the set of DHCP options you've associated with the VPC.</p>"""


# --- ec2Query ser/de ---
def serialize_ec2_query(value: Vpc, pairs: list[tuple[str, str]], prefix: str) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "owner_id" in value:
        pairs.append((f"{key_prefix}OwnerId", str(value["owner_id"])))
    if "instance_tenancy" in value:
        import capo_ec2.types.tenancy

        capo_ec2.types.tenancy.serialize_ec2_query(
            value["instance_tenancy"], pairs, f"{key_prefix}InstanceTenancy"
        )
    if "ipv6_cidr_block_association_set" in value:
        import capo_ec2.types.vpc_ipv6_cidr_block_association_set

        capo_ec2.types.vpc_ipv6_cidr_block_association_set.serialize_ec2_query(
            value["ipv6_cidr_block_association_set"],
            pairs,
            f"{key_prefix}Ipv6CidrBlockAssociationSet",
        )
    if "cidr_block_association_set" in value:
        import capo_ec2.types.vpc_cidr_block_association_set

        capo_ec2.types.vpc_cidr_block_association_set.serialize_ec2_query(
            value["cidr_block_association_set"],
            pairs,
            f"{key_prefix}CidrBlockAssociationSet",
        )
    if "is_default" in value:
        pairs.append(
            (f"{key_prefix}IsDefault", "true" if value["is_default"] else "false")
        )
    if "encryption_control" in value:
        import capo_ec2.types.vpc_encryption_control

        capo_ec2.types.vpc_encryption_control.serialize_ec2_query(
            value["encryption_control"], pairs, f"{key_prefix}EncryptionControl"
        )
    if "tags" in value:
        import capo_ec2.types.tag_list

        capo_ec2.types.tag_list.serialize_ec2_query(
            value["tags"], pairs, f"{key_prefix}TagSet"
        )
    if "block_public_access_states" in value:
        import capo_ec2.types.block_public_access_states

        capo_ec2.types.block_public_access_states.serialize_ec2_query(
            value["block_public_access_states"],
            pairs,
            f"{key_prefix}BlockPublicAccessStates",
        )
    if "network_firewall_associations" in value:
        import capo_ec2.types.network_firewall_association_set

        capo_ec2.types.network_firewall_association_set.serialize_ec2_query(
            value["network_firewall_associations"],
            pairs,
            f"{key_prefix}NetworkFirewallAssociationSet",
        )
    if "vpc_id" in value:
        pairs.append((f"{key_prefix}VpcId", str(value["vpc_id"])))
    if "state" in value:
        import capo_ec2.types.vpc_state

        capo_ec2.types.vpc_state.serialize_ec2_query(
            value["state"], pairs, f"{key_prefix}State"
        )
    if "cidr_block" in value:
        pairs.append((f"{key_prefix}CidrBlock", str(value["cidr_block"])))
    if "dhcp_options_id" in value:
        pairs.append((f"{key_prefix}DhcpOptionsId", str(value["dhcp_options_id"])))


def deserialize_ec2_query(el: Element) -> Vpc:
    out: Vpc = {}  # type: ignore[typeddict-item]
    child_owner_id = el.find("ownerId")
    if child_owner_id is not None:
        out["owner_id"] = str(child_owner_id.text or "")
    child_instance_tenancy = el.find("instanceTenancy")
    if child_instance_tenancy is not None:
        import capo_ec2.types.tenancy

        out["instance_tenancy"] = capo_ec2.types.tenancy.deserialize_ec2_query(
            child_instance_tenancy
        )
    child_ipv6_cidr_block_association_set = el.find("ipv6CidrBlockAssociationSet")
    if child_ipv6_cidr_block_association_set is not None:
        import capo_ec2.types.vpc_ipv6_cidr_block_association_set

        out["ipv6_cidr_block_association_set"] = (
            capo_ec2.types.vpc_ipv6_cidr_block_association_set.deserialize_ec2_query(
                child_ipv6_cidr_block_association_set
            )
        )
    child_cidr_block_association_set = el.find("cidrBlockAssociationSet")
    if child_cidr_block_association_set is not None:
        import capo_ec2.types.vpc_cidr_block_association_set

        out["cidr_block_association_set"] = (
            capo_ec2.types.vpc_cidr_block_association_set.deserialize_ec2_query(
                child_cidr_block_association_set
            )
        )
    child_is_default = el.find("isDefault")
    if child_is_default is not None:
        out["is_default"] = (child_is_default.text or "").lower() == "true"
    child_encryption_control = el.find("encryptionControl")
    if child_encryption_control is not None:
        import capo_ec2.types.vpc_encryption_control

        out["encryption_control"] = (
            capo_ec2.types.vpc_encryption_control.deserialize_ec2_query(
                child_encryption_control
            )
        )
    child_tags = el.find("tagSet")
    if child_tags is not None:
        import capo_ec2.types.tag_list

        out["tags"] = capo_ec2.types.tag_list.deserialize_ec2_query(child_tags)
    child_block_public_access_states = el.find("blockPublicAccessStates")
    if child_block_public_access_states is not None:
        import capo_ec2.types.block_public_access_states

        out["block_public_access_states"] = (
            capo_ec2.types.block_public_access_states.deserialize_ec2_query(
                child_block_public_access_states
            )
        )
    child_network_firewall_associations = el.find("networkFirewallAssociationSet")
    if child_network_firewall_associations is not None:
        import capo_ec2.types.network_firewall_association_set

        out["network_firewall_associations"] = (
            capo_ec2.types.network_firewall_association_set.deserialize_ec2_query(
                child_network_firewall_associations
            )
        )
    child_vpc_id = el.find("vpcId")
    if child_vpc_id is not None:
        out["vpc_id"] = str(child_vpc_id.text or "")
    child_state = el.find("state")
    if child_state is not None:
        import capo_ec2.types.vpc_state

        out["state"] = capo_ec2.types.vpc_state.deserialize_ec2_query(child_state)
    child_cidr_block = el.find("cidrBlock")
    if child_cidr_block is not None:
        out["cidr_block"] = str(child_cidr_block.text or "")
    child_dhcp_options_id = el.find("dhcpOptionsId")
    if child_dhcp_options_id is not None:
        out["dhcp_options_id"] = str(child_dhcp_options_id.text or "")
    return out
