"""Generated from Smithy shape ``com.amazonaws.ec2#SecondaryNetworkAclAssociation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.availability_zone_id
    import capo_ec2.types.availability_zone_name
    import capo_ec2.types.secondary_network_acl_association_id
    import capo_ec2.types.secondary_network_acl_association_state
    import capo_ec2.types.secondary_network_acl_id
    import capo_ec2.types.secondary_subnet_id
    import capo_ec2.types.string
    import capo_ec2.types.tag_list


class SecondaryNetworkAclAssociation(TypedDict, closed=True):
    secondary_network_acl_association_id: NotRequired[
        "capo_ec2.types.secondary_network_acl_association_id.SecondaryNetworkAclAssociationId"
    ]
    """<p>The ID of the association.</p>"""
    secondary_network_acl_association_arn: NotRequired["capo_ec2.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the association.</p>"""
    secondary_network_acl_id: NotRequired[
        "capo_ec2.types.secondary_network_acl_id.SecondaryNetworkAclId"
    ]
    """<p>The ID of the secondary network ACL.</p>"""
    secondary_subnet_id: NotRequired[
        "capo_ec2.types.secondary_subnet_id.SecondarySubnetId"
    ]
    """<p>The ID of the secondary subnet.</p>"""
    owner_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the Amazon Web Services account that owns the association.</p>"""
    availability_zone_id: NotRequired[
        "capo_ec2.types.availability_zone_id.AvailabilityZoneId"
    ]
    """<p>The ID of the Availability Zone of the association.</p>"""
    availability_zone: NotRequired[
        "capo_ec2.types.availability_zone_name.AvailabilityZoneName"
    ]
    """<p>The Availability Zone of the association.</p>"""
    state: NotRequired[
        "capo_ec2.types.secondary_network_acl_association_state.SecondaryNetworkAclAssociationState"
    ]
    """<p>The state of the association.</p>"""
    state_reason: NotRequired["capo_ec2.types.string.String"]
    """<p>The reason for the current state of the association.</p>"""
    tags: NotRequired["capo_ec2.types.tag_list.TagList"]
    """<p>The tags assigned to the association.</p>"""


# --- ec2Query ser/de ---
def serialize_ec2_query(
    value: SecondaryNetworkAclAssociation, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "secondary_network_acl_association_id" in value:
        pairs.append(
            (
                f"{key_prefix}SecondaryNetworkAclAssociationId",
                str(value["secondary_network_acl_association_id"]),
            )
        )
    if "secondary_network_acl_association_arn" in value:
        pairs.append(
            (
                f"{key_prefix}SecondaryNetworkAclAssociationArn",
                str(value["secondary_network_acl_association_arn"]),
            )
        )
    if "secondary_network_acl_id" in value:
        pairs.append(
            (
                f"{key_prefix}SecondaryNetworkAclId",
                str(value["secondary_network_acl_id"]),
            )
        )
    if "secondary_subnet_id" in value:
        pairs.append(
            (f"{key_prefix}SecondarySubnetId", str(value["secondary_subnet_id"]))
        )
    if "owner_id" in value:
        pairs.append((f"{key_prefix}OwnerId", str(value["owner_id"])))
    if "availability_zone_id" in value:
        pairs.append(
            (f"{key_prefix}AvailabilityZoneId", str(value["availability_zone_id"]))
        )
    if "availability_zone" in value:
        pairs.append((f"{key_prefix}AvailabilityZone", str(value["availability_zone"])))
    if "state" in value:
        import capo_ec2.types.secondary_network_acl_association_state

        capo_ec2.types.secondary_network_acl_association_state.serialize_ec2_query(
            value["state"], pairs, f"{key_prefix}State"
        )
    if "state_reason" in value:
        pairs.append((f"{key_prefix}StateReason", str(value["state_reason"])))
    if "tags" in value:
        import capo_ec2.types.tag_list

        capo_ec2.types.tag_list.serialize_ec2_query(
            value["tags"], pairs, f"{key_prefix}TagSet"
        )


def deserialize_ec2_query(el: Element) -> SecondaryNetworkAclAssociation:
    out: SecondaryNetworkAclAssociation = {}  # type: ignore[typeddict-item]
    child_secondary_network_acl_association_id = el.find(
        "secondaryNetworkAclAssociationId"
    )
    if child_secondary_network_acl_association_id is not None:
        out["secondary_network_acl_association_id"] = str(
            child_secondary_network_acl_association_id.text or ""
        )
    child_secondary_network_acl_association_arn = el.find(
        "secondaryNetworkAclAssociationArn"
    )
    if child_secondary_network_acl_association_arn is not None:
        out["secondary_network_acl_association_arn"] = str(
            child_secondary_network_acl_association_arn.text or ""
        )
    child_secondary_network_acl_id = el.find("secondaryNetworkAclId")
    if child_secondary_network_acl_id is not None:
        out["secondary_network_acl_id"] = str(child_secondary_network_acl_id.text or "")
    child_secondary_subnet_id = el.find("secondarySubnetId")
    if child_secondary_subnet_id is not None:
        out["secondary_subnet_id"] = str(child_secondary_subnet_id.text or "")
    child_owner_id = el.find("ownerId")
    if child_owner_id is not None:
        out["owner_id"] = str(child_owner_id.text or "")
    child_availability_zone_id = el.find("availabilityZoneId")
    if child_availability_zone_id is not None:
        out["availability_zone_id"] = str(child_availability_zone_id.text or "")
    child_availability_zone = el.find("availabilityZone")
    if child_availability_zone is not None:
        out["availability_zone"] = str(child_availability_zone.text or "")
    child_state = el.find("state")
    if child_state is not None:
        import capo_ec2.types.secondary_network_acl_association_state

        out["state"] = (
            capo_ec2.types.secondary_network_acl_association_state.deserialize_ec2_query(
                child_state
            )
        )
    child_state_reason = el.find("stateReason")
    if child_state_reason is not None:
        out["state_reason"] = str(child_state_reason.text or "")
    child_tags = el.find("tagSet")
    if child_tags is not None:
        import capo_ec2.types.tag_list

        out["tags"] = capo_ec2.types.tag_list.deserialize_ec2_query(child_tags)
    return out
