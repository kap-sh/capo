"""Generated from Smithy shape ``com.amazonaws.ec2#DescribeAddressTransfersRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.allocation_id_list
    import capo_ec2.types.boolean
    import capo_ec2.types.describe_address_transfers_max_results
    import capo_ec2.types.string


class DescribeAddressTransfersRequest(TypedDict, closed=True):
    allocation_ids: NotRequired["capo_ec2.types.allocation_id_list.AllocationIdList"]
    """<p>The allocation IDs of Elastic IP addresses.</p>"""
    next_token: NotRequired["capo_ec2.types.string.String"]
    """<p>Specify the pagination token from a previous request to retrieve the next page of results.</p>"""
    max_results: NotRequired[
        "capo_ec2.types.describe_address_transfers_max_results.DescribeAddressTransfersMaxResults"
    ]
    """<p>The maximum number of address transfers to return in one page of results.</p>"""
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: DescribeAddressTransfersRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "allocation_ids" in value:
        import capo_ec2.types.allocation_id_list

        capo_ec2.types.allocation_id_list._serialize_ec2_query(
            value["allocation_ids"], pairs, f"{key_prefix}AllocationId"
        )
    if "next_token" in value:
        pairs.append((f"{key_prefix}NextToken", str(value["next_token"])))
    if "max_results" in value:
        pairs.append((f"{key_prefix}MaxResults", str(value["max_results"])))
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
