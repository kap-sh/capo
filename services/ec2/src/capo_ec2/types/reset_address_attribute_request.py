"""Generated from Smithy shape ``com.amazonaws.ec2#ResetAddressAttributeRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.address_attribute_name
    import capo_ec2.types.allocation_id
    import capo_ec2.types.boolean


class ResetAddressAttributeRequest(TypedDict, closed=True):
    allocation_id: NotRequired["capo_ec2.types.allocation_id.AllocationId"]
    """<p>[EC2-VPC] The allocation ID.</p>"""
    attribute: NotRequired["capo_ec2.types.address_attribute_name.AddressAttributeName"]
    """<p>The attribute of the IP address.</p>"""
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: ResetAddressAttributeRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "allocation_id" in value:
        pairs.append((f"{key_prefix}AllocationId", str(value["allocation_id"])))
    if "attribute" in value:
        import capo_ec2.types.address_attribute_name

        capo_ec2.types.address_attribute_name._serialize_ec2_query(
            value["attribute"], pairs, f"{key_prefix}Attribute"
        )
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
