"""Generated from Smithy shape ``com.amazonaws.redshiftserverless#ListManagedWorkgroupsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_redshift_serverless.types.pagination_token
    import capo_redshift_serverless.types.source_arn


class ListManagedWorkgroupsRequest(TypedDict, closed=True):
    source_arn: NotRequired["capo_redshift_serverless.types.source_arn.SourceArn"]
    """<p>The Amazon Resource Name (ARN) for the managed workgroup in the Glue Data Catalog.</p>"""
    next_token: NotRequired[
        "capo_redshift_serverless.types.pagination_token.PaginationToken"
    ]
    """<p>If your initial ListManagedWorkgroups operation returns a nextToken, you can include the returned nextToken in following ListManagedWorkgroups operations, which returns results in the next page.</p>"""
    max_results: NotRequired["int"]
    """<p>An optional parameter that specifies the maximum number of results to return. You can use nextToken to display the next page of results.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ListManagedWorkgroupsRequest) -> dict:
    out: dict = {}
    if "source_arn" in value:
        out["sourceArn"] = value["source_arn"]
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    return out
