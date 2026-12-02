"""Generated from Smithy shape ``com.amazonaws.ec2#SecondaryNetworkAcl``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.availability_zone_id
    import capo_ec2.types.availability_zone_name
    import capo_ec2.types.secondary_network_acl_address_type
    import capo_ec2.types.secondary_network_acl_id
    import capo_ec2.types.secondary_network_acl_state
    import capo_ec2.types.secondary_network_id
    import capo_ec2.types.string
    import capo_ec2.types.tag_list


class SecondaryNetworkAcl(TypedDict, closed=True):
    secondary_network_acl_id: NotRequired[
        "capo_ec2.types.secondary_network_acl_id.SecondaryNetworkAclId"
    ]
    """<p>The ID of the secondary network ACL.</p>"""
    secondary_network_acl_arn: NotRequired["capo_ec2.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the secondary network ACL.</p>"""
    secondary_network_id: NotRequired[
        "capo_ec2.types.secondary_network_id.SecondaryNetworkId"
    ]
    """<p>The ID of the secondary network that contains the secondary network ACL.</p>"""
    owner_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the Amazon Web Services account that owns the secondary network ACL.</p>"""
    availability_zone_id: NotRequired[
        "capo_ec2.types.availability_zone_id.AvailabilityZoneId"
    ]
    """<p>The ID of the Availability Zone of the secondary network ACL.</p>"""
    availability_zone: NotRequired[
        "capo_ec2.types.availability_zone_name.AvailabilityZoneName"
    ]
    """<p>The Availability Zone of the secondary network ACL.</p>"""
    address_type: NotRequired[
        "capo_ec2.types.secondary_network_acl_address_type.SecondaryNetworkAclAddressType"
    ]
    """<p>The address family of the secondary network ACL.</p>"""
    state: NotRequired[
        "capo_ec2.types.secondary_network_acl_state.SecondaryNetworkAclState"
    ]
    """<p>The state of the secondary network ACL.</p>"""
    state_reason: NotRequired["capo_ec2.types.string.String"]
    """<p>The reason for the current state of the secondary network ACL.</p>"""
    tags: NotRequired["capo_ec2.types.tag_list.TagList"]
    """<p>The tags assigned to the secondary network ACL.</p>"""


# --- ec2Query ser/de ---
def serialize_ec2_query(
    value: SecondaryNetworkAcl, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "secondary_network_acl_id" in value:
        pairs.append(
            (
                f"{key_prefix}SecondaryNetworkAclId",
                str(value["secondary_network_acl_id"]),
            )
        )
    if "secondary_network_acl_arn" in value:
        pairs.append(
            (
                f"{key_prefix}SecondaryNetworkAclArn",
                str(value["secondary_network_acl_arn"]),
            )
        )
    if "secondary_network_id" in value:
        pairs.append(
            (f"{key_prefix}SecondaryNetworkId", str(value["secondary_network_id"]))
        )
    if "owner_id" in value:
        pairs.append((f"{key_prefix}OwnerId", str(value["owner_id"])))
    if "availability_zone_id" in value:
        pairs.append(
            (f"{key_prefix}AvailabilityZoneId", str(value["availability_zone_id"]))
        )
    if "availability_zone" in value:
        pairs.append((f"{key_prefix}AvailabilityZone", str(value["availability_zone"])))
    if "address_type" in value:
        import capo_ec2.types.secondary_network_acl_address_type

        capo_ec2.types.secondary_network_acl_address_type.serialize_ec2_query(
            value["address_type"], pairs, f"{key_prefix}AddressType"
        )
    if "state" in value:
        import capo_ec2.types.secondary_network_acl_state

        capo_ec2.types.secondary_network_acl_state.serialize_ec2_query(
            value["state"], pairs, f"{key_prefix}State"
        )
    if "state_reason" in value:
        pairs.append((f"{key_prefix}StateReason", str(value["state_reason"])))
    if "tags" in value:
        import capo_ec2.types.tag_list

        capo_ec2.types.tag_list.serialize_ec2_query(
            value["tags"], pairs, f"{key_prefix}TagSet"
        )


def deserialize_ec2_query(el: Element) -> SecondaryNetworkAcl:
    out: SecondaryNetworkAcl = {}  # type: ignore[typeddict-item]
    child_secondary_network_acl_id = el.find("secondaryNetworkAclId")
    if child_secondary_network_acl_id is not None:
        out["secondary_network_acl_id"] = str(child_secondary_network_acl_id.text or "")
    child_secondary_network_acl_arn = el.find("secondaryNetworkAclArn")
    if child_secondary_network_acl_arn is not None:
        out["secondary_network_acl_arn"] = str(
            child_secondary_network_acl_arn.text or ""
        )
    child_secondary_network_id = el.find("secondaryNetworkId")
    if child_secondary_network_id is not None:
        out["secondary_network_id"] = str(child_secondary_network_id.text or "")
    child_owner_id = el.find("ownerId")
    if child_owner_id is not None:
        out["owner_id"] = str(child_owner_id.text or "")
    child_availability_zone_id = el.find("availabilityZoneId")
    if child_availability_zone_id is not None:
        out["availability_zone_id"] = str(child_availability_zone_id.text or "")
    child_availability_zone = el.find("availabilityZone")
    if child_availability_zone is not None:
        out["availability_zone"] = str(child_availability_zone.text or "")
    child_address_type = el.find("addressType")
    if child_address_type is not None:
        import capo_ec2.types.secondary_network_acl_address_type

        out["address_type"] = (
            capo_ec2.types.secondary_network_acl_address_type.deserialize_ec2_query(
                child_address_type
            )
        )
    child_state = el.find("state")
    if child_state is not None:
        import capo_ec2.types.secondary_network_acl_state

        out["state"] = capo_ec2.types.secondary_network_acl_state.deserialize_ec2_query(
            child_state
        )
    child_state_reason = el.find("stateReason")
    if child_state_reason is not None:
        out["state_reason"] = str(child_state_reason.text or "")
    child_tags = el.find("tagSet")
    if child_tags is not None:
        import capo_ec2.types.tag_list

        out["tags"] = capo_ec2.types.tag_list.deserialize_ec2_query(child_tags)
    return out
