"""Generated from Smithy shape ``com.amazonaws.ec2#CreateDhcpOptionsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.new_dhcp_configuration_list
    import capo_ec2.types.tag_specification_list


class CreateDhcpOptionsRequest(TypedDict, closed=True):
    dhcp_configurations: NotRequired[
        "capo_ec2.types.new_dhcp_configuration_list.NewDhcpConfigurationList"
    ]
    """<p>A DHCP configuration option.</p>"""
    tag_specifications: NotRequired[
        "capo_ec2.types.tag_specification_list.TagSpecificationList"
    ]
    """<p>The tags to assign to the DHCP option.</p>"""
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: CreateDhcpOptionsRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "dhcp_configurations" in value:
        import capo_ec2.types.new_dhcp_configuration_list

        capo_ec2.types.new_dhcp_configuration_list._serialize_ec2_query(
            value["dhcp_configurations"], pairs, f"{key_prefix}DhcpConfiguration"
        )
    if "tag_specifications" in value:
        import capo_ec2.types.tag_specification_list

        capo_ec2.types.tag_specification_list._serialize_ec2_query(
            value["tag_specifications"], pairs, f"{key_prefix}TagSpecification"
        )
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
