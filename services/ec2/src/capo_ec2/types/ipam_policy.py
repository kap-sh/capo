"""Generated from Smithy shape ``com.amazonaws.ec2#IpamPolicy``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.ipam_id
    import capo_ec2.types.ipam_policy_id
    import capo_ec2.types.ipam_policy_state
    import capo_ec2.types.resource_arn
    import capo_ec2.types.string
    import capo_ec2.types.tag_list


class IpamPolicy(TypedDict, closed=True):
    owner_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The account ID that owns the IPAM policy.</p>"""
    ipam_policy_id: NotRequired["capo_ec2.types.ipam_policy_id.IpamPolicyId"]
    """<p>The ID of the IPAM policy.</p>"""
    ipam_policy_arn: NotRequired["capo_ec2.types.resource_arn.ResourceArn"]
    """<p>The Amazon Resource Name (ARN) of the IPAM policy.</p>"""
    ipam_policy_region: NotRequired["capo_ec2.types.string.String"]
    """<p>The Region of the IPAM policy.</p>"""
    state: NotRequired["capo_ec2.types.ipam_policy_state.IpamPolicyState"]
    """<p>The state of the IPAM policy.</p>"""
    state_message: NotRequired["capo_ec2.types.string.String"]
    """<p>A message about the state of the IPAM policy.</p>"""
    tags: NotRequired["capo_ec2.types.tag_list.TagList"]
    """<p>The tags assigned to the IPAM policy.</p>"""
    ipam_id: NotRequired["capo_ec2.types.ipam_id.IpamId"]
    """<p>The ID of the IPAM this policy belongs to.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> IpamPolicy:
    out: IpamPolicy = {}  # type: ignore[typeddict-item]
    child_owner_id = el.find("ownerId")
    if child_owner_id is not None:
        out["owner_id"] = str(child_owner_id.text or "")
    child_ipam_policy_id = el.find("ipamPolicyId")
    if child_ipam_policy_id is not None:
        out["ipam_policy_id"] = str(child_ipam_policy_id.text or "")
    child_ipam_policy_arn = el.find("ipamPolicyArn")
    if child_ipam_policy_arn is not None:
        out["ipam_policy_arn"] = str(child_ipam_policy_arn.text or "")
    child_ipam_policy_region = el.find("ipamPolicyRegion")
    if child_ipam_policy_region is not None:
        out["ipam_policy_region"] = str(child_ipam_policy_region.text or "")
    child_state = el.find("state")
    if child_state is not None:
        import capo_ec2.types.ipam_policy_state

        out["state"] = capo_ec2.types.ipam_policy_state._deserialize_ec2_query(
            child_state
        )
    child_state_message = el.find("stateMessage")
    if child_state_message is not None:
        out["state_message"] = str(child_state_message.text or "")
    child_tags = el.find("tagSet")
    if child_tags is not None:
        import capo_ec2.types.tag_list

        out["tags"] = capo_ec2.types.tag_list._deserialize_ec2_query(child_tags)
    child_ipam_id = el.find("ipamId")
    if child_ipam_id is not None:
        out["ipam_id"] = str(child_ipam_id.text or "")
    return out
