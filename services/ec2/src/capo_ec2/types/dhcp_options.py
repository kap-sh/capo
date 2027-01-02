"""Generated from Smithy shape ``com.amazonaws.ec2#DhcpOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.dhcp_configuration_list
    import capo_ec2.types.string
    import capo_ec2.types.tag_list


class DhcpOptions(TypedDict, closed=True):
    owner_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the Amazon Web Services account that owns the DHCP options set.</p>"""
    tags: NotRequired["capo_ec2.types.tag_list.TagList"]
    """<p>Any tags assigned to the DHCP options set.</p>"""
    dhcp_options_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the set of DHCP options.</p>"""
    dhcp_configurations: NotRequired[
        "capo_ec2.types.dhcp_configuration_list.DhcpConfigurationList"
    ]
    """<p>The DHCP options in the set.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> DhcpOptions:
    out: DhcpOptions = {}  # type: ignore[typeddict-item]
    child_owner_id = el.find("ownerId")
    if child_owner_id is not None:
        out["owner_id"] = str(child_owner_id.text or "")
    child_tags = el.find("tagSet")
    if child_tags is not None:
        import capo_ec2.types.tag_list

        out["tags"] = capo_ec2.types.tag_list._deserialize_ec2_query(child_tags)
    child_dhcp_options_id = el.find("dhcpOptionsId")
    if child_dhcp_options_id is not None:
        out["dhcp_options_id"] = str(child_dhcp_options_id.text or "")
    child_dhcp_configurations = el.find("dhcpConfigurationSet")
    if child_dhcp_configurations is not None:
        import capo_ec2.types.dhcp_configuration_list

        out["dhcp_configurations"] = (
            capo_ec2.types.dhcp_configuration_list._deserialize_ec2_query(
                child_dhcp_configurations
            )
        )
    return out
