"""Generated from Smithy shape ``com.amazonaws.ec2#DescribeCapacityManagerDataExportsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.capacity_manager_data_export_id_set
    import capo_ec2.types.describe_capacity_manager_data_exports_request_max_results
    import capo_ec2.types.filter_list
    import capo_ec2.types.string


class DescribeCapacityManagerDataExportsRequest(TypedDict, closed=True):
    capacity_manager_data_export_ids: NotRequired[
        "capo_ec2.types.capacity_manager_data_export_id_set.CapacityManagerDataExportIdSet"
    ]
    """<p> The IDs of the data export configurations to describe. If not specified, all export configurations are returned. </p>"""
    max_results: NotRequired[
        "capo_ec2.types.describe_capacity_manager_data_exports_request_max_results.DescribeCapacityManagerDataExportsRequestMaxResults"
    ]
    """<p> The maximum number of results to return in a single call. If not specified, up to 1000 results are returned. </p>"""
    next_token: NotRequired["capo_ec2.types.string.String"]
    """<p> The token for the next page of results. Use this value in a subsequent call to retrieve additional results. </p>"""
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p> Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>. </p>"""
    filters: NotRequired["capo_ec2.types.filter_list.FilterList"]
    """<p> One or more filters to narrow the results. Supported filters include export status, creation date, and S3 bucket name. </p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: DescribeCapacityManagerDataExportsRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "capacity_manager_data_export_ids" in value:
        import capo_ec2.types.capacity_manager_data_export_id_set

        capo_ec2.types.capacity_manager_data_export_id_set._serialize_ec2_query(
            value["capacity_manager_data_export_ids"],
            pairs,
            f"{key_prefix}CapacityManagerDataExportId",
        )
    if "max_results" in value:
        pairs.append((f"{key_prefix}MaxResults", str(value["max_results"])))
    if "next_token" in value:
        pairs.append((f"{key_prefix}NextToken", str(value["next_token"])))
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
    if "filters" in value:
        import capo_ec2.types.filter_list

        capo_ec2.types.filter_list._serialize_ec2_query(
            value["filters"], pairs, f"{key_prefix}Filter"
        )
