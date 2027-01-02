"""Generated from Smithy shape ``com.amazonaws.ec2#DescribeApplicationStatusChecksRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.application_status_check_id_list
    import capo_ec2.types.boolean
    import capo_ec2.types.describe_application_status_checks_max_results
    import capo_ec2.types.filter_list
    import capo_ec2.types.string


class DescribeApplicationStatusChecksRequest(TypedDict, closed=True):
    application_status_check_ids: NotRequired[
        "capo_ec2.types.application_status_check_id_list.ApplicationStatusCheckIdList"
    ]
    """<p>The IDs of the application status checks to describe.</p>"""
    filters: NotRequired["capo_ec2.types.filter_list.FilterList"]
    """<p>The filters.</p> <ul> <li> <p> <code>aggregation</code> – The aggregation setting. Valid values: <code>included</code> and <code>excluded</code>.</p> </li> </ul>"""
    max_results: NotRequired[
        "capo_ec2.types.describe_application_status_checks_max_results.DescribeApplicationStatusChecksMaxResults"
    ]
    """<p>The maximum number of items to return for this request. To get the next page of items, make another request with the token returned in the output. For more information, see <a href="https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Query-Requests.html#api-pagination">Pagination</a>.</p>"""
    next_token: NotRequired["capo_ec2.types.string.String"]
    """<p>The token returned from a previous paginated request. Pagination continues from the end of the items returned by the previous request.</p>"""
    include_all: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Specifies whether to include recently deleted application status checks that remain available during the deletion grace period. If you omit this parameter or set it to <code>false</code>, the response includes only active checks.</p>"""
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the operation, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: DescribeApplicationStatusChecksRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "application_status_check_ids" in value:
        import capo_ec2.types.application_status_check_id_list

        capo_ec2.types.application_status_check_id_list._serialize_ec2_query(
            value["application_status_check_ids"],
            pairs,
            f"{key_prefix}ApplicationStatusCheckId",
        )
    if "filters" in value:
        import capo_ec2.types.filter_list

        capo_ec2.types.filter_list._serialize_ec2_query(
            value["filters"], pairs, f"{key_prefix}Filter"
        )
    if "max_results" in value:
        pairs.append((f"{key_prefix}MaxResults", str(value["max_results"])))
    if "next_token" in value:
        pairs.append((f"{key_prefix}NextToken", str(value["next_token"])))
    if "include_all" in value:
        pairs.append(
            (f"{key_prefix}IncludeAll", "true" if value["include_all"] else "false")
        )
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
