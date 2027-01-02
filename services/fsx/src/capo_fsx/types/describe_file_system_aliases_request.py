"""Generated from Smithy shape ``com.amazonaws.fsx#DescribeFileSystemAliasesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.client_request_token
    import capo_fsx.types.file_system_id
    import capo_fsx.types.max_results
    import capo_fsx.types.next_token


class DescribeFileSystemAliasesRequest(TypedDict, closed=True):
    client_request_token: NotRequired[
        "capo_fsx.types.client_request_token.ClientRequestToken"
    ]
    file_system_id: NotRequired["capo_fsx.types.file_system_id.FileSystemId"]
    """<p>The ID of the file system to return the associated DNS aliases for (String).</p>"""
    max_results: NotRequired["capo_fsx.types.max_results.MaxResults"]
    """<p>Maximum number of DNS aliases to return in the response (integer). This parameter value must be greater than 0. The number of items that Amazon FSx returns is the minimum of the <code>MaxResults</code> parameter specified in the request and the service's internal maximum number of items per page.</p>"""
    next_token: NotRequired["capo_fsx.types.next_token.NextToken"]
    """<p>Opaque pagination token returned from a previous <code>DescribeFileSystemAliases</code> operation (String). If a token is included in the request, the action continues the list from where the previous returning call left off.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DescribeFileSystemAliasesRequest) -> dict:
    out: dict = {}
    if "client_request_token" in value:
        out["ClientRequestToken"] = value["client_request_token"]
    if "file_system_id" in value:
        out["FileSystemId"] = value["file_system_id"]
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out
