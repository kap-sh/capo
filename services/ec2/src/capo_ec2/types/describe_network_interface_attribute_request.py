"""Generated from Smithy shape ``com.amazonaws.ec2#DescribeNetworkInterfaceAttributeRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.network_interface_attribute
    import capo_ec2.types.network_interface_id


class DescribeNetworkInterfaceAttributeRequest(TypedDict, closed=True):
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""
    network_interface_id: NotRequired[
        "capo_ec2.types.network_interface_id.NetworkInterfaceId"
    ]
    """<p>The ID of the network interface.</p>"""
    attribute: NotRequired[
        "capo_ec2.types.network_interface_attribute.NetworkInterfaceAttribute"
    ]
    """<p>The attribute of the network interface. This parameter is required.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: DescribeNetworkInterfaceAttributeRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
    if "network_interface_id" in value:
        pairs.append(
            (f"{key_prefix}NetworkInterfaceId", str(value["network_interface_id"]))
        )
    if "attribute" in value:
        import capo_ec2.types.network_interface_attribute

        capo_ec2.types.network_interface_attribute._serialize_ec2_query(
            value["attribute"], pairs, f"{key_prefix}Attribute"
        )
