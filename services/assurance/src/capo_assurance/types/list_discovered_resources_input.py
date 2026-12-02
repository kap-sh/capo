"""Generated from Smithy shape ``com.amazonaws.assurance#ListDiscoveredResourcesInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.aws_account_id
    import capo_assurance.types.environment_arn
    import capo_assurance.types.max_results
    import capo_assurance.types.pagination_token
    import capo_assurance.types.project_name


class ListDiscoveredResourcesInput(TypedDict, closed=True):
    environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn"
    """<p>The ARN of this governance environment.</p>"""
    project: NotRequired["capo_assurance.types.project_name.ProjectName"]
    """<p>The name of the project.</p>"""
    account_id: NotRequired["capo_assurance.types.aws_account_id.AwsAccountId"]
    """<p>The AWS account whose resources the operation returns. When set, the operation returns only resources owned by this account.</p>"""
    max_results: NotRequired["capo_assurance.types.max_results.MaxResults"]
    """<p>The maximum number of records to return on one page. If you omit it, the operation uses its default page size. If more records are available, use the <code>nextToken</code> value from the response to get the next page.</p>"""
    next_token: NotRequired["capo_assurance.types.pagination_token.PaginationToken"]
    """<p>The pagination token returned by a previous request. Use it to retrieve the next page of results. If the value is null, there are no more results to return.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ListDiscoveredResourcesInput) -> dict:
    out: dict = {}
    out["environmentArn"] = value["environment_arn"]
    if "project" in value:
        out["project"] = value["project"]
    if "account_id" in value:
        out["accountId"] = value["account_id"]
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


def deserialize_cbor(data: dict) -> ListDiscoveredResourcesInput:
    out: ListDiscoveredResourcesInput = {}  # type: ignore[typeddict-item]
    if data.get("environmentArn") is not None:
        out["environment_arn"] = data["environmentArn"]
    else:
        out["environment_arn"] = ""
    if data.get("project") is not None:
        out["project"] = data["project"]
    if data.get("accountId") is not None:
        out["account_id"] = data["accountId"]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
