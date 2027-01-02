"""Generated from Smithy shape ``com.amazonaws.ec2#DescribeAddressesAttributeRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.address_attribute_name
    import capo_ec2.types.address_max_results
    import capo_ec2.types.allocation_ids
    import capo_ec2.types.boolean
    import capo_ec2.types.next_token


class DescribeAddressesAttributeRequest(TypedDict, closed=True):
    allocation_ids: NotRequired["capo_ec2.types.allocation_ids.AllocationIds"]
    """<p>[EC2-VPC] The allocation IDs.</p>"""
    attribute: NotRequired["capo_ec2.types.address_attribute_name.AddressAttributeName"]
    """<p>The attribute of the IP address.</p>"""
    next_token: NotRequired["capo_ec2.types.next_token.NextToken"]
    """<p>The token for the next page of results.</p>"""
    max_results: NotRequired["capo_ec2.types.address_max_results.AddressMaxResults"]
    """<p>The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned <code>nextToken</code> value.</p>"""
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: DescribeAddressesAttributeRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "allocation_ids" in value:
        import capo_ec2.types.allocation_ids

        capo_ec2.types.allocation_ids._serialize_ec2_query(
            value["allocation_ids"], pairs, f"{key_prefix}AllocationId"
        )
    if "attribute" in value:
        import capo_ec2.types.address_attribute_name

        capo_ec2.types.address_attribute_name._serialize_ec2_query(
            value["attribute"], pairs, f"{key_prefix}Attribute"
        )
    if "next_token" in value:
        pairs.append((f"{key_prefix}NextToken", str(value["next_token"])))
    if "max_results" in value:
        pairs.append((f"{key_prefix}MaxResults", str(value["max_results"])))
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
