"""Generated from Smithy shape ``com.amazonaws.ec2#NetworkAcl``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.network_acl_association_list
    import capo_ec2.types.network_acl_entry_list
    import capo_ec2.types.string
    import capo_ec2.types.tag_list


class NetworkAcl(TypedDict, closed=True):
    associations: NotRequired[
        "capo_ec2.types.network_acl_association_list.NetworkAclAssociationList"
    ]
    """<p>Any associations between the network ACL and your subnets</p>"""
    entries: NotRequired["capo_ec2.types.network_acl_entry_list.NetworkAclEntryList"]
    """<p>The entries (rules) in the network ACL.</p>"""
    is_default: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Indicates whether this is the default network ACL for the VPC.</p>"""
    network_acl_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the network ACL.</p>"""
    tags: NotRequired["capo_ec2.types.tag_list.TagList"]
    """<p>Any tags assigned to the network ACL.</p>"""
    vpc_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the VPC for the network ACL.</p>"""
    owner_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the Amazon Web Services account that owns the network ACL.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> NetworkAcl:
    out: NetworkAcl = {}  # type: ignore[typeddict-item]
    child_associations = el.find("associationSet")
    if child_associations is not None:
        import capo_ec2.types.network_acl_association_list

        out["associations"] = (
            capo_ec2.types.network_acl_association_list._deserialize_ec2_query(
                child_associations
            )
        )
    child_entries = el.find("entrySet")
    if child_entries is not None:
        import capo_ec2.types.network_acl_entry_list

        out["entries"] = capo_ec2.types.network_acl_entry_list._deserialize_ec2_query(
            child_entries
        )
    child_is_default = el.find("default")
    if child_is_default is not None:
        out["is_default"] = (child_is_default.text or "").lower() == "true"
    child_network_acl_id = el.find("networkAclId")
    if child_network_acl_id is not None:
        out["network_acl_id"] = str(child_network_acl_id.text or "")
    child_tags = el.find("tagSet")
    if child_tags is not None:
        import capo_ec2.types.tag_list

        out["tags"] = capo_ec2.types.tag_list._deserialize_ec2_query(child_tags)
    child_vpc_id = el.find("vpcId")
    if child_vpc_id is not None:
        out["vpc_id"] = str(child_vpc_id.text or "")
    child_owner_id = el.find("ownerId")
    if child_owner_id is not None:
        out["owner_id"] = str(child_owner_id.text or "")
    return out
