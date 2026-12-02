"""Generated from Smithy shape ``com.amazonaws.ecrpublic#DescribeEntitledRepositoriesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecr_public.types.max_results
    import capo_ecr_public.types.next_token


class DescribeEntitledRepositoriesRequest(TypedDict, closed=True):
    next_token: NotRequired["capo_ecr_public.types.next_token.NextToken"]
    """<p>The <code>nextToken</code> value that's returned from a previous paginated <code>DescribeEntitledRepositories</code> request. Pagination continues from the end of the previous results. A <code>nextToken</code> is valid only for the account that received it. If the request fails with <code>InvalidParameterException</code> because the token no longer matches, start again without a <code>nextToken</code>.</p> <note> <p>This token should be treated as an opaque identifier that is only used to retrieve the next items in a list and not for other programmatic purposes.</p> </note>"""
    max_results: NotRequired["capo_ecr_public.types.max_results.MaxResults"]
    """<p>The maximum number of results that <code>DescribeEntitledRepositories</code> returns in paginated output. You can specify a value between 1 and 1000. If you don't use this parameter, <code>DescribeEntitledRepositories</code> returns up to 100 results. A page can contain fewer than <code>maxResults</code> results, or none, and still return a <code>nextToken</code>. Keep sending requests until <code>nextToken</code> is <code>null</code>.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: DescribeEntitledRepositoriesRequest) -> dict:
    out: dict = {}
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    return out


def deserialize_aws_json_1_1(data: dict) -> DescribeEntitledRepositoriesRequest:
    out: DescribeEntitledRepositoriesRequest = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    return out
