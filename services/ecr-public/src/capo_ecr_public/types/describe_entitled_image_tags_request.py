"""Generated from Smithy shape ``com.amazonaws.ecrpublic#DescribeEntitledImageTagsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecr_public.types.max_results
    import capo_ecr_public.types.next_token
    import capo_ecr_public.types.registry_alias_name
    import capo_ecr_public.types.repository_name


class DescribeEntitledImageTagsRequest(TypedDict, closed=True):
    repository_name: "capo_ecr_public.types.repository_name.RepositoryName"
    """<p>The name of the premium repository that contains the image tags to describe.</p>"""
    registry_alias: "capo_ecr_public.types.registry_alias_name.RegistryAliasName"
    """<p>The registry alias of the publisher that owns the premium repository. The alias is the first part of the premium repository URI.</p>"""
    next_token: NotRequired["capo_ecr_public.types.next_token.NextToken"]
    """<p>The <code>nextToken</code> value that's returned from a previous paginated <code>DescribeEntitledImageTags</code> request where you used <code>maxResults</code> and the results exceeded the value of that parameter. Pagination continues from the end of the previous results that returned the <code>nextToken</code> value. If there are no more results to return, this value is <code>null</code>.</p> <note> <p>This token should be treated as an opaque identifier that is only used to retrieve the next items in a list and not for other programmatic purposes.</p> </note>"""
    max_results: NotRequired["capo_ecr_public.types.max_results.MaxResults"]
    """<p>The maximum number of results that <code>DescribeEntitledImageTags</code> returns in paginated output. When you use this parameter, <code>DescribeEntitledImageTags</code> returns only <code>maxResults</code> results in a single page along with a <code>nextToken</code> response element. To see the remaining results, send another <code>DescribeEntitledImageTags</code> request with the returned <code>nextToken</code> value. You can specify a value between 1 and 1000. If you don't use this parameter, <code>DescribeEntitledImageTags</code> returns up to 100 results and a <code>nextToken</code> value, if applicable.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: DescribeEntitledImageTagsRequest) -> dict:
    out: dict = {}
    out["repositoryName"] = value["repository_name"]
    out["registryAlias"] = value["registry_alias"]
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    return out


def deserialize_aws_json_1_1(data: dict) -> DescribeEntitledImageTagsRequest:
    out: DescribeEntitledImageTagsRequest = {}  # type: ignore[typeddict-item]
    if data.get("repositoryName") is not None:
        out["repository_name"] = data["repositoryName"]
    else:
        out["repository_name"] = ""
    if data.get("registryAlias") is not None:
        out["registry_alias"] = data["registryAlias"]
    else:
        out["registry_alias"] = ""
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    return out
