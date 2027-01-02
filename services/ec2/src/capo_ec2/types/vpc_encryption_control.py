"""Generated from Smithy shape ``com.amazonaws.ec2#VpcEncryptionControl``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.string
    import capo_ec2.types.tag_list
    import capo_ec2.types.vpc_encryption_control_exclusions
    import capo_ec2.types.vpc_encryption_control_id
    import capo_ec2.types.vpc_encryption_control_mode
    import capo_ec2.types.vpc_encryption_control_state
    import capo_ec2.types.vpc_id


class VpcEncryptionControl(TypedDict, closed=True):
    vpc_id: NotRequired["capo_ec2.types.vpc_id.VpcId"]
    """<p>The ID of the VPC associated with the encryption control configuration.</p>"""
    vpc_encryption_control_id: NotRequired[
        "capo_ec2.types.vpc_encryption_control_id.VpcEncryptionControlId"
    ]
    """<p>The ID of the VPC Encryption Control configuration.</p>"""
    mode: NotRequired[
        "capo_ec2.types.vpc_encryption_control_mode.VpcEncryptionControlMode"
    ]
    """<p>The encryption mode for the VPC Encryption Control configuration.</p>"""
    state: NotRequired[
        "capo_ec2.types.vpc_encryption_control_state.VpcEncryptionControlState"
    ]
    """<p>The current state of the VPC Encryption Control configuration.</p>"""
    state_message: NotRequired["capo_ec2.types.string.String"]
    """<p>A message providing additional information about the encryption control state.</p>"""
    resource_exclusions: NotRequired[
        "capo_ec2.types.vpc_encryption_control_exclusions.VpcEncryptionControlExclusions"
    ]
    """<p>Information about resource exclusions for the VPC Encryption Control configuration.</p>"""
    tags: NotRequired["capo_ec2.types.tag_list.TagList"]
    """<p>The tags assigned to the VPC Encryption Control configuration.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> VpcEncryptionControl:
    out: VpcEncryptionControl = {}  # type: ignore[typeddict-item]
    child_vpc_id = el.find("vpcId")
    if child_vpc_id is not None:
        out["vpc_id"] = str(child_vpc_id.text or "")
    child_vpc_encryption_control_id = el.find("vpcEncryptionControlId")
    if child_vpc_encryption_control_id is not None:
        out["vpc_encryption_control_id"] = str(
            child_vpc_encryption_control_id.text or ""
        )
    child_mode = el.find("mode")
    if child_mode is not None:
        import capo_ec2.types.vpc_encryption_control_mode

        out["mode"] = capo_ec2.types.vpc_encryption_control_mode._deserialize_ec2_query(
            child_mode
        )
    child_state = el.find("state")
    if child_state is not None:
        import capo_ec2.types.vpc_encryption_control_state

        out["state"] = (
            capo_ec2.types.vpc_encryption_control_state._deserialize_ec2_query(
                child_state
            )
        )
    child_state_message = el.find("stateMessage")
    if child_state_message is not None:
        out["state_message"] = str(child_state_message.text or "")
    child_resource_exclusions = el.find("resourceExclusions")
    if child_resource_exclusions is not None:
        import capo_ec2.types.vpc_encryption_control_exclusions

        out["resource_exclusions"] = (
            capo_ec2.types.vpc_encryption_control_exclusions._deserialize_ec2_query(
                child_resource_exclusions
            )
        )
    child_tags = el.find("tagSet")
    if child_tags is not None:
        import capo_ec2.types.tag_list

        out["tags"] = capo_ec2.types.tag_list._deserialize_ec2_query(child_tags)
    return out
